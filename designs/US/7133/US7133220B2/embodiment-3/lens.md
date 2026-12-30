# Reproduction lens, 5 elements, 81.503 mm, f/4.96

- lens: US7133220B2/embodiment-3
- source: US7133220B2
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 81.503
- f_number: 4.96
- half_field_deg: 19.7
- magnification: -0.2362
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading an original, method and
apparatus for reading an original, and image forming apparatus". It has 5 elements and 2 aspheric
surfaces. The focal length is 81.503 mm at f/4.96, with a half field of 19.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the column "ne" of the patent. The Abbe number is that
  of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 404.07 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.142 | 6.34 | 1.79331 / 41.63 | element 1, asphere |
| 2 | 70.027 | 0.1 | air |  |
| 3 | 50.803 | 2.07 | 1.64997 / 31.35 | element 2 |
| 4 | 15.872 | 13.179 | air |  |
| 5 | infinity | 5.919 | air | stop |
| 6 | 115.786 | 6.18 | 1.81387 / 39.52 | element 3, asphere |
| 7 | -16.873 | 9.346 | 1.65222 / 33.84 | element 4 |
| 8 | 67.873 | 3.927 | air |  |
| 9 | -104.08 | 4.959 | 1.71615 / 53.9 | element 5 |
| 10 | -52.467 | 72.725872 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.47345 | 2.37697E-06 | 5.34943E-09 | -1.17279E-11 | 2.60656E-14 |
| 6 | -11.0046 | -8.6349E-07 | -1.47483E-08 | 1.29599E-10 | -5.45254E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.503 | mm | 0.326 | printed | lens table of Embodiment 3 in text.md |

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
