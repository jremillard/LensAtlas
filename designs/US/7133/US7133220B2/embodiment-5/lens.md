# Reproduction lens, 5 elements, 84.532 mm, f/5.01

- lens: US7133220B2/embodiment-5
- source: US7133220B2
- example: Embodiment 5, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.532
- f_number: 5.01
- half_field_deg: 19
- magnification: -0.2362
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading an original, method and
apparatus for reading an original, and image forming apparatus". It has 5 elements and one aspheric
surface. The focal length is 84.532 mm at f/5.01, with a half field of 19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the column "ne" of the patent. The Abbe number is that
  of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 406.451 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.051 | 6.403 | 1.83930 / 37.3 | element 1 |
| 2 | 93.332 | 3.269 | air |  |
| 3 | 30.621 | 4.787 | 1.48866 / 70.4 | element 2 |
| 4 | 475.204 | 1.5 | 1.71559 / 27.97 | element 3 |
| 5 | 20.376 | 7.645 | air |  |
| 6 | infinity | 12.193 | air | stop |
| 7 | -14.634 | 5.433 | 1.85540 / 23.8 | element 4, asphere |
| 8 | -20.7 | 0.1 | air |  |
| 9 | -130.896 | 6.825 | 1.62533 / 60.34 | element 5 |
| 10 | -29.219 | 73.973932 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.22916 | 5.60667E-06 | 1.22914E-07 | -9.83972E-10 | 7.57302E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.532 | mm | 0.338 | printed | lens table of Embodiment 5 in text.md |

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
