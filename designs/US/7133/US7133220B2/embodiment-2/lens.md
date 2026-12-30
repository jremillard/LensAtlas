# Reproduction lens, 5 elements, 80.643 mm, f/4.96

- lens: US7133220B2/embodiment-2
- source: US7133220B2
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 80.643
- f_number: 4.96
- half_field_deg: 19.9
- magnification: -0.2362
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading an original, method and
apparatus for reading an original, and image forming apparatus". It has 5 elements and one aspheric
surface. The focal length is 80.643 mm at f/4.96, with a half field of 19.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the column "ne" of the patent. The Abbe number is that
  of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 411.545 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.816 | 6.775 | 1.74689 / 49.33 | element 1, asphere |
| 2 | 620.577 | 0.1 | air |  |
| 3 | 168.619 | 1.5 | 1.59911 / 39.22 | element 2 |
| 4 | 16.188 | 7.297 | air |  |
| 5 | infinity | 4.142 | air | stop |
| 6 | -225.417 | 9.382 | 1.71615 / 53.94 | element 3 |
| 7 | -14.284 | 3.993 | 1.55098 / 45.82 | element 4 |
| 8 | -73.804 | 0.1 | air |  |
| 9 | 90.254 | 9.412 | 1.65222 / 33.84 | element 5 |
| 10 | 60.644 | 76.834073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.58442 | -5.449E-07 | -7.06818E-09 | -1.70944E-11 | -1.00091E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.643 | mm | 0.323 | printed | lens table of Embodiment 2 in text.md |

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
