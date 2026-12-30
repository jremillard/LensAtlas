# Document scanner lens, 5 elements, 70.53 mm, f/4.5

- lens: US7027236B2/embodiment-3
- source: US7027236B2
- example: Embodiment 3, tables 7 and 8 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 70.53
- f_number: 4.5
- half_field_deg: 17
- magnification: -0.16535
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Original reading lens, original
reading lens unit, original reading device, and image forming device". It has 5 elements and 1
aspheric surface. The focal length is 70.53 mm at f/4.5, with a half field of 17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), column ne; the printed focal length belongs to it.
  The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 462.175 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.421 | 3.53 | 1.71615 / 53.94 | element 1 |
| 2 | 57.289 | 0.1 | air |  |
| 3 | 20.177 | 6.098 | 1.72793 / 37.99 | element 2 |
| 4 | -529.871 | 2.379 | 1.67764 / 32.17 | element 3 |
| 5 | 11.167 | 7.489 | air |  |
| 6 | infinity | 5.192 | air | stop |
| 7 | -29.079 | 4.104 | 1.69416 / 31.16 | element 4 |
| 8 | -69.839 | 5.034 | air | asphere |
| 9 | -249.523 | 7.5 | 1.48914 / 70.44 | element 5 |
| 10 | -18.375 | 60.56263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -8.0883 | 1.02524E-05 | 4.83573E-08 | -4.51561E-10 | 2.09909E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70.53 | mm | 0.282 | printed | Embodiment 3, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the contact glass (3.2 mm) on which the original lies and the cover glass
  (1 mm) of the sensor, but not their distances from the lens. They are left out here.
- The object distance is calculated from the printed magnification. The lens images an original up
  to 152.4 mm from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
