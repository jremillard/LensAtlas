# Infrared lens, 3 elements, 1.99 mm, f/2.4

- lens: US9341815B1/embodiment-2
- source: US9341815B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 2.4
- half_field_deg: 33
- wavelength_um: 0.81
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.99 mm at f/2.4, with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.81 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.952 | 0.572 | 1.528 / 55.7 | element 1, asphere |
| 2 | -71.643 | 0.002 | air | asphere |
| 3 | infinity | 0.274 | air | stop |
| 4 | -0.869 | 0.603 | 1.528 / 55.7 | element 2, asphere |
| 5 | -0.312 | 0.035 | air | asphere |
| 6 | -1.214 | 0.283 | 1.631 / 21.5 | element 3, asphere |
| 7 | 0.67 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.511 / 64.2 |  |
| 9 | infinity | 0.261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.20585 | -2.0225E-02 | -7.7181E-02 | -1.0311E-01 | -1.1378E+00 | -3.0309E+00 | -8.7068E-01 | 4.965E+00 |
| 2 | -90 | -2.9746E-01 | -1.3164E+00 | 3.8863E+00 | -1.8311E+01 | 8.316E+01 | -2.069E-08 | -8.4984E-09 |
| 4 | 1.9219 | -5.9521E-01 | -2.6354E+00 | 5.9104E+01 | -7.4996E+02 | 4.2192E+03 | -6.8951E+03 | 6.6018E-09 |
| 5 | -4.5663 | -4.5232E+00 | 4.487E+01 | -3.7328E+02 | 1.9331E+03 | -5.8282E+03 | 9.3693E+03 | -6.0937E+03 |
| 6 | -84.382 | -1.4139E+00 | 7.9114E+00 | -7.4114E+01 | 3.8321E+02 | -1.0423E+03 | 1.408E+03 | -7.3866E+02 |
| 7 | -14.82 | -8.5871E-01 | 1.636E+00 | -3.9217E+00 | 7.1303E+00 | -8.1344E+00 | 4.6997E+00 | -9.5481E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.67 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.65 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
