# Infrared lens, 2 elements, 0.43 mm, f/1.3

- lens: US12411312B2/embodiment-9
- source: US12411312B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.43
- f_number: 1.3
- half_field_deg: 33.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system and time of
flight sensing module". It has 2 elements and 4 aspheric surfaces. The focal length is 0.43 mm at
f/1.3, with a half field of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.017 | air | stop |
| 2 | -100 | 0.274 | 1.634 / 20.4 | element 1, asphere |
| 3 | -0.2512 | -0.022 | air | asphere |
| 4 | infinity | 0.096 | air |  |
| 5 | -0.2333 | 0.221 | 1.634 / 20.4 | element 2, asphere |
| 6 | -0.2434 | 0.316 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 90 | 4.94709E+01 | -1.10285E+04 | 1.09481E+06 | -6.22239E+07 | 2.012E+09 | -3.45243E+10 | 2.44784E+11 |
| 3 | -1.26277 | 1.38498E+01 | -1.17097E+03 | 5.03162E+04 | -1.21143E+06 | 1.55011E+07 | -7.80713E+07 | 0 |
| 5 | -2.1965 | -6.65608E+00 | 3.16069E+02 | -9.18702E+03 | 2.80506E+05 | -3.7781E+06 | 2.12519E+07 | -3.76148E+07 |
| 6 | -3.67531 | -1.43492E+01 | -3.40836E+02 | 3.9572E+04 | -1.44942E+06 | 2.87179E+07 | -3.22429E+08 | 1.931E+09 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 5 | 0 |
| 6 | -4.77191E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.43 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.18 | mm | 0.00944 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
