# Reproduction lens, 6 elements, 20.373 mm, f/5.6

- lens: US8854701B2/embodiment-1
- source: US8854701B2
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 20.373
- f_number: 5.6
- half_field_deg: not given
- magnification: -0.11102
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Image-forming lens, image reader, and
image-forming device". It has 6 elements and 5 aspheric surfaces. The focal length is 20.373 mm at
f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), the Abbe number as printed (d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 205.805 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 152.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.899 | 3.114 | 1.69661 / 53.18 | element 1, asphere |
| 2 | 42.428 | 1.5 | 1.85504 / 23.77 | element 2 |
| 3 | 10.714 | 1.448 | air | asphere |
| 4 | infinity | 0.131 | air | stop |
| 5 | -18.208 | 2.79 | 1.69417 / 31.08 | element 3, asphere |
| 6 | -12.864 | 0.1 | air |  |
| 7 | -21.737 | 4.079 | 1.62033 / 63.33 | element 4 |
| 8 | -6.052 | 6.151 | air |  |
| 9 | -8.7 | 1.5 | 1.69417 / 31.08 | element 5 |
| 10 | -47.557 | 7.971 | air | asphere |
| 11 | -189.311 | 1.577 | 1.53088 / 55.53 | element 6 |
| 12 | 74.483 | 2.4436 | air | asphere, to the image |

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

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent prints indices at the d and the e line. The focal length is that of the e line,
  so those are used.
- Object distance: calculated from the printed magnification, -0.11102, like the distance of the
  image.
- Between the last surface and the image the patent has a cover glass 0.7 mm thick (index 1.51825 at
  the e line), and before the object a contact glass 3.2 mm thick. Both are left out. The printed
  back focus of 1.483 mm is the air before the cover glass.
