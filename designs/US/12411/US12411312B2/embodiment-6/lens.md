# Infrared lens, 2 elements, 1.35 mm, f/1.45

- lens: US12411312B2/embodiment-6
- source: US12411312B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 1.45
- half_field_deg: 27.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system and time of
flight sensing module". It has 2 elements and 4 aspheric surfaces. The focal length is 1.35 mm at
f/1.45, with a half field of 27.5 degrees.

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
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop |
| 2 | 0.5583 | 0.583 | 1.641 / 19.452 | element 1, asphere |
| 3 | 1.0728 | 0.128 | air | asphere |
| 4 | infinity | 0.106 | air |  |
| 5 | -2.8866 | 0.513 | 1.655 / 18.4 | element 2, asphere |
| 6 | -3.4282 | 0.254 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.99078 | 1.38126E+00 | -3.02012E+00 | 9.10826E+01 | -1.231E+03 | 9.60482E+03 | -4.1857E+04 | 9.59338E+04 |
| 3 | -9.35699 | 3.69062E+00 | -1.54735E+02 | 7.05912E+03 | -1.79177E+05 | 2.65171E+06 | -2.23561E+07 | 9.82159E+07 |
| 5 | -67 | 3.80224E+00 | -6.38466E+02 | 3.39345E+04 | -1.07337E+06 | 2.07423E+07 | -2.46772E+08 | 1.74626E+09 |
| 6 | 9.11009 | 3.49106E-01 | -2.10078E+01 | 3.03497E+02 | -2.9451E+03 | 1.74282E+04 | -6.3115E+04 | 1.35236E+05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -8.84676E+04 | 0 |
| 3 | -1.68629E+08 | 0 |
| 5 | -6.64911E+09 | 1.02061E+10 |
| 6 | -1.5556E+05 | 7.22252E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.26 | mm | 0.0101 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -44.64 | mm | 0.357 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
