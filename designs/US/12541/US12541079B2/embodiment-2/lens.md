# Infrared lens, 3 elements, 1.13 mm, f/1.4

- lens: US12541079B2/embodiment-2
- source: US12541079B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.13
- f_number: 1.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.13 mm at f/1.4, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.011 | air | stop |
| 2 | 1.9481 | 0.401 | 1.641 / 19.5 | element 1, asphere |
| 3 | -1.3494 | 0.225 | air | asphere |
| 4 | -0.3266 | 0.22 | 1.641 / 19.5 | element 2, asphere |
| 5 | -0.4665 | 0.035 | air | asphere |
| 6 | 0.8306 | 0.283 | 1.641 / 19.5 | element 3, asphere |
| 7 | 1.9397 | 0.302 | air | asphere |
| 8 | infinity | 0.21 | 1.508 / 64.2 |  |
| 9 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.31027 | -3.2327996E-01 | -5.7182939E+00 | 5.6811235E+01 | -3.6011167E+02 | 6.0838131E+02 | 0 | 0 |
| 3 | -1.35649 | -8.8511616E-01 | -1.3168453E+00 | 8.8396106E-01 | -4.0705184E+00 | -2.3614401E+01 | 7.8752194E+01 | 0 |
| 4 | -1 | 9.4953085E-01 | 8.0849988E+00 | -6.0672033E+01 | 1.6850588E+02 | -1.025317E+02 | -1.017774E+02 | 0 |
| 5 | -1 | -3.1281972E-01 | 1.1050942E+01 | -5.4024076E+01 | 1.3740674E+02 | -1.9154647E+02 | 1.1652053E+02 | 0 |
| 6 | -1.79664 | -1.2499733E+00 | 9.8977054E+00 | -4.9284228E+01 | 1.4883313E+02 | -2.791685E+02 | 2.5406162E+02 | -7.6479636E+01 |
| 7 | -2.64515 | -4.4732275E-01 | 1.9653659E+00 | 3.7819351E+00 | -3.923779E+01 | 7.2859008E+01 | -4.5931253E+01 | 4.9181635E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.13 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
