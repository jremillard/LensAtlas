# Infrared lens, 6 elements, 1.9 mm, f/1.43

- lens: US10228535B2/embodiment-4
- source: US10228535B2
- example: Embodiment 4, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 1.43
- half_field_deg: 53
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 6 elements and 2 aspheric surfaces. The focal
length is 1.9 mm at f/1.43, with a half field of 53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.253 | 0.8 | 1.818 / 23.8 | element 1 |
| 2 | 2.428 | 1.842 | air |  |
| 3 | -16.317 | 2.266 | 1.509 / 64.2 | element 2 |
| 4 | 6.324 | 0.472 | air |  |
| 5 | 32.577 | 0.909 | 1.618 / 23.5 | element 3, asphere |
| 6 | 27.311 | 0.691 | air | asphere |
| 7 | 10.227 | 1.998 | 1.818 / 23.8 | element 4 |
| 8 | -3.825 | -0.006 | air |  |
| 9 | infinity | 2.162 | air | stop |
| 10 | 8.297 | 2.152 | 1.818 / 23.8 | element 5 |
| 11 | -7.723 | 0.313 | air |  |
| 12 | -3.62 | 0.6 | 1.818 / 23.8 | element 6 |
| 13 | -7.233 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.509 / 64.2 |  |
| 15 | infinity | 0.901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 29.986 | 2.3805E-03 | 3.6523E-04 | -2.2083E-04 | -2.704E-05 | 5.9511E-19 | -5.0706E-21 | -8.4709E-23 |
| 6 | 30 | 1.3743E-02 | 1.3247E-03 | -5.6953E-05 | -3.2601E-05 | -5.3066E-19 | 9.1345E-21 | 6.7187E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.82 | mm | 0.0386 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.66 | mm | 0.0693 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -292.68 | mm | 2.34 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.21 | mm | 0.0417 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.58 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
