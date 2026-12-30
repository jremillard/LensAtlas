# Camera lens, 5 elements, 16.004 mm, f/2.05

- lens: US12422649B2/table-7
- source: US12422649B2
- example: Table 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.004
- f_number: 2.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 16.004 mm at f/2.05.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4775 | 1.6831 | 1.59 / 61.16 | element 1, asphere |
| 2 | 6.3033 | 5.3732 | air | asphere |
| 3 | infinity | -0.173 | air | stop |
| 4 | 10.7406 | 4.7164 | 1.59 / 61.16 | element 2, asphere |
| 5 | -14.3999 | 0.1 | air | asphere |
| 6 | 20.5356 | 3.2947 | 1.5 / 81.59 | element 3 |
| 7 | -13.9256 | 4.6944 | 1.67 / 32.18 | element 4 |
| 8 | 7.2325 | 0.7613 | air |  |
| 9 | 9.8042 | 5 | 1.75 / 35.02 | element 5 |
| 10 | 13.3262 | 0.5 | air |  |
| 11 | infinity | 0.55 | 1.52 / 64.21 |  |
| 12 | infinity | 2.5 | air |  |
| 13 | infinity | 0.5 | 1.52 / 64.21 |  |
| 14 | infinity | 0.5021 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.1084 | -7.3713E-04 | -2.2276E-05 | 8.9991E-07 | -2.3214E-08 | 2.9046E-10 |
| 2 | -1.7756 | -1.0961E-03 | -2.0793E-05 | 1.5105E-06 | -4.8231E-08 | 6.9288E-10 |
| 4 | 0 | -2.7953E-05 | -2.6147E-07 | 4.978E-09 | 6.7265E-10 | 6.5113E-12 |
| 5 | 0 | 2.396E-04 | 1.5436E-06 | 2.456E-08 | -5.5382E-10 | 3.4112E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.004 | mm | 0.064 | printed | lens table of Table 7 in text.md |
| bf | paraxial focus from the last surface with power |  | 4.5521 | mm | 0.0182 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.40487). The
  patent means something else, or the number was misread.
