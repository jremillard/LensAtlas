# Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, fifth example

- lens: US8199400B2/table-10
- source: US8199400B2
- example: Tables 10 and 10A, Fig. 10, in text.md
- type: lithography, mirrors and lenses
- elements: 45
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

- Object at a distance of 35 from surface 1, in a medium 1.00030168.
- Stop: surface 39.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: object heights up to 66.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 287.201368 | 23.165416 | 1.5607857 |  |
| 2 | sphere | 9548.563984 | 5.351787 | 1.00029966 |  |
| 3 | sphere | 237.938727 | 27.034898 | 1.5607857 |  |
| 4 | sphere | 9748.474128 | 5.009226 | 1.00029966 |  |
| 5 | sphere | 162.029839 | 30.440188 | 1.5607857 |  |
| 6 | sphere | 97.700439 | 24.108143 | 1.00029966 |  |
| 7 | sphere | 285.67649 | 59.994975 | 1.5607857 |  |
| 8 | sphere | -212.500863 | 1.413267 | 1.00029966 |  |
| 9 | sphere | 231.286954 | 59.984338 | 1.5607857 |  |
| 10 | sphere | -272.808567 | 19.053716 | 1.00029966 |  |
| 11 | sphere | 470.335844 | 27.320605 | 1.5607857 |  |
| 12 | sphere | -139.04097 | 1.780746 | 1.00029966 |  |
| 13 | sphere | -127.442683 | 14.466354 | 1.5607857 |  |
| 14 | sphere | -301.722518 | 29.641205 | 1.00029966 |  |
| 15 | sphere | -87.764582 | 15.000004 | 1.5607857 |  |
| 16 | sphere | -141.229355 | 34.507463 | 1.00029966 |  |
| 17 | sphere | -259.685309 | 20.689312 | 1.5607857 |  |
| 18 | sphere | -163.685953 | 1.001108 | 1.00029966 |  |
| 19 | sphere | -425.644839 | 25.473178 | 1.5607857 |  |
| 20 | sphere | -177.604049 | 271.436522 | 1.00029966 |  |
| 21 | even asphere | -192.411117 | -231.436522 | mirror |  |
| 22 | even asphere | 181.316474 | 275.635733 | mirror |  |
| 23 | sphere | 160.280773 | 39.766183 | 1.5607857 |  |
| 24 | sphere | 433.630809 | 1.168124 | 1.00029966 |  |
| 25 | sphere | 172.894805 | 12.000005 | 1.5607857 |  |
| 26 | even asphere | 142.708343 | 25.834202 | 1.00029966 |  |
| 27 | sphere | -522.138568 | 12 | 1.5607857 |  |
| 28 | sphere | 98.617841 | 39.707255 | 1.00029966 |  |
| 29 | sphere | -242.043593 | 13.973969 | 1.5607857 |  |
| 30 | even asphere | -428.430378 | 1.113943 | 1.00029966 |  |
| 31 | even asphere | 1395.872365 | 59.770439 | 1.5607857 |  |
| 32 | sphere | -200.881136 | 0.999953 | 1.00029966 |  |
| 33 | sphere | -796.373326 | 36.651147 | 1.5607857 |  |
| 34 | sphere | -231.145256 | 0.999958 | 1.00029966 |  |
| 35 | sphere | 1394.739591 | 34.401193 | 1.5607857 |  |
| 36 | sphere | -367.962973 | 0.999965 | 1.00029966 |  |
| 37 | even asphere | 501.517244 | 61.420268 | 1.5607857 |  |
| 38 | sphere | -252.939454 | -26.770128 | 1.00029966 |  |
| 39 | sphere | infinity | 27.770123 | 1.00029966 | plane of the aperture stop |
| 40 | sphere | 219.357199 | 45.58316 | 1.5607857 |  |
| 41 | even asphere | -692.879408 | 0.999976 | 1.00029966 |  |
| 42 | sphere | 89.810973 | 40.252244 | 1.5607857 |  |
| 43 | sphere | 252.083859 | 1.000011 | 1.00029966 |  |
| 44 | sphere | 72.146642 | 41.286323 | 1.5607857 |  |
| 45 | sphere | infinity | 3 | 1.43667693 | water |
| 46 | sphere | infinity |  |  | image |

Materials with their indices: LUFTV193 (air) 1.00030168; SIO2V (fused silica) 1.5607857; N2VP950
(nitrogen) 1.00029966; H2OV193 (water) 1.43667693.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 21 | -0.459313 | 0 | 1.02E-14 | -5.02E-19 | 7.89E-23 | -5.82E-27 | 2.63E-31 | -6.44E-36 | 6.64E-41 |
| 22 | -0.341948 | 0 | -4.95E-15 | 2.15E-19 | -9.13E-23 | 1.06E-26 | -7.2E-31 | 2.52E-35 | -3.58E-40 |
| 26 | 0 | -8.7E-08 | -1.61E-12 | 1.9E-16 | -5.76E-20 | 1.91E-23 | -5.62E-27 | 7.41E-31 | -4.73E-35 |
| 30 | 0 | 1.71E-07 | 6.01E-12 | 5.8E-17 | -5.21E-20 | -8.66E-24 | -1.36E-27 | 6.08E-31 | -5.19E-35 |
| 31 | 0 | -5.72E-08 | -2.3E-13 | 1.96E-16 | -1.01E-20 | -1.44E-23 | 2.35E-27 | -1.26E-31 | -3.01E-36 |
| 37 | 0 | -5.65E-08 | 8.17E-14 | 8.43E-17 | -7.58E-22 | -6.19E-26 | -8.89E-31 | 1E-34 | -1.44E-39 |
| 41 | 0 | -2.58E-08 | 3.95E-12 | -2.5E-16 | 2.34E-20 | -2.23E-24 | 1.68E-28 | -7.72E-33 | 1.6E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0001 | printed | text, "for example, 4:1" |
| bf | paraxial image distance from the last surface |  | 3 | mm | 0.002 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the aspheric terms with three digits only. As printed, the light of the off-axis
  field comes together within a few waves; changes of the terms inside this rounding bring it to
  about 0.004 waves rms for points 68 to 98 % of the way out in the field, as good as the 4 to 6
  thousandths of a wave the text gives. So the table is right, but a computer model needs the terms
  optimized again.
- The field is a rectangle beside the axis, up to 66 mm from it on the mask. On the axis the mirrors
  stand in the way; the axis is used only to check the table.
- The patents US8208198B2, US8208199B2, US8416490B2, US8355201B2 and US8908269B2 print the same
  tables.
- The space before the first surface is air of index 1.00030168 by the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
