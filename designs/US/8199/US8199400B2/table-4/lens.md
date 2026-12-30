# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, second example

- lens: US8199400B2/table-4
- source: US8199400B2
- example: Tables 4 and 4A, Fig. 4, in text.md
- type: lithography, mirrors and lenses
- elements: 17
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

- Object at a distance of 35.793949 from surface 1.
- Stop: surface 23.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: object heights up to 66.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 120.118526 | 42.934369 | 1.5607857 |  |
| 2 | sphere | 412.405523 | 126.645729 | air |  |
| 3 | sphere | 633.242338 | 22.659816 | 1.5607857 |  |
| 4 | sphere | -210.086581 | 46.042292 | air |  |
| 5 | sphere | 130.137899 | 30.712802 | 1.5607857 |  |
| 6 | sphere | -522.603119 | 34.752273 | air |  |
| 7 | sphere | -1187.517919 | 12 | 1.5607857 |  |
| 8 | sphere | 114.106019 | 28.350504 | air |  |
| 9 | sphere | 222.108344 | 30.902208 | 1.5607857 |  |
| 10 | sphere | -299.15163 | 256.466683 | air |  |
| 11 | even asphere | -150.205889 | -216.466684 | mirror |  |
| 12 | even asphere | 198.80711 | 372.659505 | mirror |  |
| 13 | sphere | 281.738211 | 19.28133 | 1.5607857 |  |
| 14 | sphere | 125.854932 | 30.787413 | air |  |
| 15 | sphere | 774.983336 | 12 | 1.5607857 |  |
| 16 | sphere | 190.931672 | 31.687547 | air |  |
| 17 | sphere | -741.767142 | 42.517621 | 1.5607857 |  |
| 18 | sphere | -141.29554 | 16.921402 | air |  |
| 19 | sphere | 161.709504 | 50.734927 | 1.5607857 |  |
| 20 | even asphere | 256.329089 | 15.962417 | air |  |
| 21 | sphere | 231.628153 | 52.349429 | 1.5607857 |  |
| 22 | sphere | -355.162157 | 24.394096 | air |  |
| 23 | sphere | infinity | 0 | air | plane of the aperture stop |
| 24 | sphere | 298.995001 | 34.357885 | 1.5607857 |  |
| 25 | sphere | -413.984465 | 1 | air |  |
| 26 | sphere | 175.550604 | 30.458976 | 1.5607857 |  |
| 27 | sphere | 577.927994 | 1 | air |  |
| 28 | sphere | 62.317914 | 30.663962 | 1.5607857 |  |
| 29 | sphere | 131.702852 | 0.1 | air |  |
| 30 | sphere | 50 | 29.329548 | 1.5607857 |  |
| 31 | sphere | infinity | 3 | 1.43667693 | water |
| 32 | sphere | infinity |  |  | image |

Materials with their indices: SIO2V (fused silica) 1.5607857; H2OV193 (water) 1.43667693.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.536388 | 0 | 1.4E-13 | -1.27E-17 | 1.6E-21 | -8.54E-26 | 2.08E-30 |
| 12 | -0.289717 | 0 | 1.67E-15 | 7.77E-21 | 1.74E-23 | -1.14E-27 | 3.15E-32 |
| 20 | 0 | 1.38E-07 | 1.67E-12 | -1.05E-16 | 6.8E-21 | -2.06E-24 | 1.25E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 4 |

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
