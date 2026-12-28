# Wide-angle lens, 8 elements, 1.173 mm, f/4.37

- lens: US11460676B2/example-4
- source: US11460676B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.173
- f_number: 4.37
- half_field_deg: 69.6
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Objective optical system and endoscope".
It has 8 elements and one aspheric surface. The focal length is 1.173 mm at f/4.37, with a half
field of 69.6 degrees.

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
- Half field: 69.6 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88815 / 40.76 | element 1 |
| 2 | 1.767 | 0.6201 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.12 |  |
| 4 | infinity | 0.2296 | air |  |
| 5 | -3.8611 | 0.32 | 1.88815 / 40.76 | element 2 |
| 6 | 1.5941 | 0.871 | 1.85504 / 23.78 | element 3 |
| 7 | -9.6188 | 0.43375 | air |  |
| 8 | 2.0496 | 1.0018 | 1.48915 / 70.23 | element 4 |
| 9 | 2.6514 | 1.80847 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | 4.5635 | 0.52 | 1.68084 / 54.89 | element 5 |
| 12 | -1.2808 | 0.3 | 1.79196 / 47.37 | element 6 |
| 13 | -11.8873 | 1.2686 | air |  |
| 14 | -69.4642 | 0.9 | 1.68084 / 54.89 | element 7, asphere |
| 15 | -1.4727 | 0.35 | 1.85504 / 23.78 | element 8 |
| 16 | -2.3227 | 0.11 | air |  |
| 17 | infinity | 0.2 | 1.54617 / 69.87 |  |
| 18 | infinity | 0.16 | 1.3786 / 106.18 |  |
| 19 | infinity | 0.22 | air |  |
| 20 | infinity | 6.541 | 1.64129 / 55.38 |  |
| 21 | infinity | 0.3198 | 1.507 / 63.26 |  |
| 22 | infinity | 0.000359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 303.7869 | -1.3218E-02 | 2.5417E-05 | 2.5201E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.173 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 69.6 deg | 1.141 | mm | 0.0228 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
