# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, first example

- lens: US8199400B2/table-2
- source: US8199400B2
- example: Tables 2 and 2A, Fig. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.2
- wavelength_um: 0.1933
- reading: AI

## Description

A projection system by Carl Zeiss SMT for printing the finest structures of computer chips with
light of 193 nm and water between lens and wafer, from the patent "Catadioptric projection
objective". All lenses and the two concave mirrors stand on one straight axis; the light forms two
pictures on its way, both between the mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 35.375532 from surface 1.
- Stop: surface 21.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: object heights up to 66.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 131.949135 | 35.970704 | 1.56038308 |  |
| 2 | sphere | 406.761557 | 104.80906 | air |  |
| 3 | sphere | 3059.843345 | 27.506721 | 1.56038308 |  |
| 4 | sphere | -198.500428 | 1.017885 | air |  |
| 5 | sphere | 130.040913 | 27.00543 | 1.5607857 |  |
| 6 | sphere | 645.092151 | 131.039998 | air |  |
| 7 | sphere | 295.611694 | 27.141936 | 1.5607857 |  |
| 8 | sphere | -488.184201 | 269.934616 | air |  |
| 9 | even asphere | -168.378905 | -229.757172 | mirror |  |
| 10 | even asphere | 191.880744 | 321.03168 | mirror |  |
| 11 | sphere | 3866.479073 | 15 | 1.56038308 |  |
| 12 | sphere | 200.296391 | 23.187613 | air |  |
| 13 | sphere | -853.282183 | 12 | 1.56038308 |  |
| 14 | sphere | 183.221555 | 40.757592 | air |  |
| 15 | sphere | -260.121033 | 40.375633 | 1.56038308 |  |
| 16 | sphere | -119.830244 | 1.000373 | air |  |
| 17 | sphere | 377.105699 | 25.88629 | 1.56038308 |  |
| 18 | even asphere | 806.870168 | 6.60952 | air |  |
| 19 | sphere | 402.481304 | 53.968509 | 1.56038308 |  |
| 20 | sphere | -239.942098 | 30.458674 | air |  |
| 21 | sphere | infinity | 0 | air | plane of the aperture stop |
| 22 | sphere | 448.147113 | 83.062268 | 1.56038308 |  |
| 23 | sphere | -279.740357 | 1 | air |  |
| 24 | sphere | 225.5812 | 54.802627 | 1.56038308 |  |
| 25 | sphere | -998.977091 | 1 | air |  |
| 26 | sphere | 66.501558 | 33.495315 | 1.56038308 |  |
| 27 | sphere | 131.610919 | 0.100001 | air |  |
| 28 | sphere | 49.614771 | 31.476238 | 1.56038308 |  |
| 29 | sphere | infinity | 3 | 1.43667693 | water |
| 30 | sphere | infinity |  |  | image |

Materials with their indices: SILUV (fused silica) 1.56038308; SIO2V (fused silica) 1.5607857;
H2OV193 (water) 1.43667693.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | -0.452326 | 0 | 7.69E-14 | -1.99E-18 | 4.9E-22 | -2.26E-26 | 5.71E-31 |
| 10 | -0.261902 | 0 | -1.44E-15 | 2.07E-19 | -1.14E-23 | -5.61E-28 | 4E-32 |
| 18 | 0 | 9.85E-08 | 6.78E-13 | -8.47E-17 | -2.33E-21 | -3.9E-27 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A simple example with few aspheres: by the text it is not fully corrected. The aspheric terms are
  printed with three digits only, and traced in space the light of the off-axis field comes together
  only within 10 to 50 waves.
- The field is a rectangle beside the axis, up to 66 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
