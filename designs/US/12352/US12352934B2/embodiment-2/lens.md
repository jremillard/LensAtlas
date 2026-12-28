# Infrared lens, 2 elements, 1.5 mm, f/2.15

- lens: US12352934B2/embodiment-2
- source: US12352934B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.5
- f_number: 2.15
- half_field_deg: 12
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Projection lens system, projection
apparatus and electronic device". It has 2 elements and 4 aspheric surfaces. The focal length is 1.5
mm at f/2.15, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 0.53388 | 0.699 | 1.634 / 20.4 | element 1, asphere |
| 3 | 0.6842 | 0.169 | air | asphere |
| 4 | -0.8463 | 0.721 | 1.634 / 20.4 | element 2, asphere |
| 5 | -0.50536 | 0.252 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.28174E-02 | -7.45498E-01 | -7.62894E+00 | 1.19339E+02 | -4.85982E+02 |
| 3 | 0 | 3.20884E+00 | -7.21354E+01 | 2.84983E+03 | -6.01165E+04 | 5.35239E+05 |
| 4 | 0 | -2.63167E+00 | -2.47388E+02 | 1.03875E+04 | -2.5032E+05 | 1.985E+06 |
| 5 | 0 | 7.46907E-01 | -1.64895E+01 | 2.28584E+02 | -1.44039E+03 | 3.63308E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
