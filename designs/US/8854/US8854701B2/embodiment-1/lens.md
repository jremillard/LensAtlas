# Reproduction lens, 6 elements, 20.373 mm, f/5.6

- lens: US8854701B2/embodiment-1
- source: US8854701B2
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.373
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Image-forming lens, image reader, and
image-forming device". It has 6 elements and 5 aspheric surfaces. The focal length is 20.373 mm at
f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.899 | 3.114 | 1.6935 / 53.18 | element 1, asphere |
| 2 | 42.428 | 1.5 | 1.84666 / 23.77 | element 2 |
| 3 | 10.714 | 1.448 | air | asphere |
| 4 | infinity | 0.131 | air | stop |
| 5 | -18.208 | 2.79 | 1.68893 / 31.08 | element 3, asphere |
| 6 | -12.864 | 0.1 | air |  |
| 7 | -21.737 | 4.079 | 1.618 / 63.33 | element 4 |
| 8 | -6.052 | 6.151 | air |  |
| 9 | -8.7 | 1.5 | 1.68893 / 31.08 | element 5 |
| 10 | -47.557 | 7.971 | air | asphere |
| 11 | -189.311 | 1.577 | 1.52861 / 55.53 | element 6 |
| 12 | 74.483 | 0.7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.94444E-04 | 1.90265E-06 | 3.57879E-08 | 1.19522E-10 |
| 3 | 0 | 9.25694E-04 | -6.94114E-06 | 4.51781E-06 | -3.80294E-07 |
| 5 | 0 | -7.99162E-04 | -9.18788E-05 | 1.31807E-05 | -2.01982E-06 |
| 10 | 0 | 9.42068E-05 | -6.93578E-07 | 3.73858E-09 | -9.48401E-12 |
| 12 | 0 | -4.42217E-05 | -1.55545E-08 | 6.03535E-11 | -1.49961E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.373 | mm | 0.0815 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.483 | mm | 0.0102 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.196366). The
  patent means something else, or the number was misread.
