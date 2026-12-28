# Wide-angle lens, 8 elements, 1.151 mm, f/4.21

- lens: US11460676B2/example-3
- source: US11460676B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.151
- f_number: 4.21
- half_field_deg: 70.5
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Objective optical system and endoscope".
It has 8 elements and one aspheric surface. The focal length is 1.151 mm at f/4.21, with a half
field of 70.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.5 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88815 / 40.76 | element 1 |
| 2 | 1.6216 | 0.5194 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.12 |  |
| 4 | infinity | 0.2296 | air |  |
| 5 | -3.8454 | 0.32 | 1.88815 / 40.76 | element 2 |
| 6 | 1.718 | 0.871 | 1.85504 / 23.78 | element 3 |
| 7 | -8.8093 | 0.26875 | air |  |
| 8 | 1.8043 | 0.6868 | 1.48915 / 70.23 | element 4 |
| 9 | 2.238 | 1.84054 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | 4.1205 | 0.52 | 1.68084 / 54.89 | element 5 |
| 12 | -1.2815 | 0.3 | 1.79196 / 47.37 | element 6 |
| 13 | -7.8787 | 1.6625 | air |  |
| 14 | -306.9738 | 1.1 | 1.68084 / 54.89 | element 7, asphere |
| 15 | -1.4965 | 0.35 | 1.85504 / 23.78 | element 8 |
| 16 | -2.4287 | 0.1692 | air |  |
| 17 | infinity | 0.2 | 1.54617 / 69.87 |  |
| 18 | infinity | 0.16 | 1.3786 / 106.18 |  |
| 19 | infinity | 0.22 | air |  |
| 20 | infinity | 5.541 | 1.64129 / 55.38 |  |
| 21 | infinity | 0.3199 | 1.507 / 63.26 |  |
| 22 | infinity | -0.00005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 129.6954 | -1.3827E-02 | 3.0751E-04 | 1.4007E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.151 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.5 deg | 1.141 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
