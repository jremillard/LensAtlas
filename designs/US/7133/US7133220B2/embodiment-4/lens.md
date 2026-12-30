# Reproduction lens, 5 elements, 81.814 mm, f/4.46

- lens: US7133220B2/embodiment-4
- source: US7133220B2
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 81.814
- f_number: 4.46
- half_field_deg: 19.6
- magnification: -0.2362
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading an original, method and
apparatus for reading an original, and image forming apparatus". It has 5 elements and one aspheric
surface. The focal length is 81.814 mm at f/4.46, with a half field of 19.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the column "ne" of the patent. The Abbe number is that
  of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 408.335 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.118 | 10 | 1.82086 / 45.7 | element 1, asphere |
| 2 | 271.007 | 0.1 | air |  |
| 3 | 74.199 | 1.5 | 1.70795 / 32.61 | element 2 |
| 4 | 19.049 | 8.347 | air |  |
| 5 | infinity | 9.502 | air | stop |
| 6 | -36.761 | 1.5 | 1.59696 / 35.5 | element 3 |
| 7 | 54.704 | 6.927 | 1.82016 / 46.6 | element 4 |
| 8 | -33.591 | 0.1 | air |  |
| 9 | 34.759 | 1.5 | 1.83228 / 34.84 | element 5 |
| 10 | 31.56 | 80.95949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.61636 | 1.83234E-07 | 1.51715E-09 | -1.87652E-11 | 3.0198E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.814 | mm | 0.327 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.2362, like the distance of the
  image.
- Field: the patent prints the half angle and an object height Y of 152.4.
- The patent also prints a contact glass of 3.2 in front of the object side and a cover glass of 1.0
  (both 1.51872 at the e line) in front of the sensor, but not their distances. They are left out
  here.
