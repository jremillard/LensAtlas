# Camera lens, 5 elements, 16.276 mm, f/2

- lens: US12422649B2/table-1
- source: US12422649B2
- example: Table 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.276
- f_number: 2
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 16.276 mm at f/2, with a half field of 15.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.4964 | 3.4715 | 1.59 / 61.16 | element 1, asphere |
| 2 | 7.1246 | 6.7983 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 21.9898 | 4.9977 | 1.59 / 61.16 | element 2, asphere |
| 5 | -12.593 | 0.1 | air | asphere |
| 6 | 11.8571 | 2.8742 | 1.5 / 81.59 | element 3 |
| 7 | -21.6696 | 4.8 | 1.67 / 32.18 | element 4 |
| 8 | 7.018 | 0.7613 | air |  |
| 9 | 10.346 | 5.29 | 1.75 / 35.02 | element 5 |
| 10 | 14.2351 | 0.5 | air |  |
| 11 | infinity | 0.55 | 1.52 / 64.21 |  |
| 12 | infinity | 2 | air |  |
| 13 | infinity | 0.5 | 1.52 / 64.21 |  |
| 14 | infinity | 1.1098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.7753 | -2.6132E-04 | -5.0403E-06 | 5.4604E-08 | -2.1957E-09 | 2.7354E-11 |
| 2 | -0.5435 | -5.0086E-04 | -1.1586E-05 | 1.2826E-07 | -5.8298E-09 | 1.1735E-10 |
| 4 | 0 | -2.0722E-04 | -5.2275E-06 | -1.3882E-07 | 1.3956E-09 | -1.6988E-10 |
| 5 | 0 | -9.9322E-05 | -2.7354E-06 | -1.2137E-07 | 1.8727E-09 | -4.6946E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.2759 | mm | 0.0651 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 4.6598 | mm | 0.0186 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.51895). The
  patent means something else, or the number was misread.
