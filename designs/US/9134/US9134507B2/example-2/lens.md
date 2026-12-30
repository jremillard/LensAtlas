# Camera lens, 6 elements, 18.34 mm, f/2.88

- lens: US9134507B2/example-2
- source: US9134507B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.34
- f_number: 2.88
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal device". It has 6 elements and 2 aspheric surfaces. The focal length is 18.34 mm at f/2.88,
with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.757 | 0.8 | 1.48749 / 70.45 | element 1 |
| 2 | 14.461 | 1.79 | air | asphere |
| 3 | -19.505 | 0.8 | 1.84666 / 23.78 | element 2 |
| 4 | -45.354 | 0.2 | air |  |
| 5 | 16.326 | 2.54 | 1.7725 / 49.62 | element 3 |
| 6 | -22.028 | 1.52 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 13.757 | 2.89 | 1.83481 / 42.72 | element 4 |
| 9 | -8.979 | 1.65 | 1.68893 / 31.16 | element 5 |
| 10 | 13.233 | 1.86 | air |  |
| 11 | -12.445 | 1.2 | 1.83441 / 37.28 | element 6 |
| 12 | -13.926 | 12.441 | air | asphere |
| 13 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.499909 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.79018 | 1.47147E-04 | -1.66166E-06 | 1.5922E-07 | -3.48523E-09 |
| 12 | -2.38795 | 1.75179E-04 | 4.15425E-06 | 1.26254E-07 | -7.3691E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.34 | mm | 0.0734 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the aspheric term A6 of surface 12 is 4.15425E-06, not 4.15425E-07; the
  power of ten is wrong in the patent. Traced with TrueRay, the light spots from the middle to the
  edge of the field are now 4.7, 7, 9, 15 micrometers (rms radius); with the printed value they are
  9, 63, 130, 366. No other single wrong digit, sign or power of ten in the table does as well, and
  the printed focal lengths don't depend on this value.
