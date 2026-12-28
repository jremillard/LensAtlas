# Infrared lens, 4 elements, 2.52 mm, f/2.05

- lens: US12271053B2/embodiment-5
- source: US12271053B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.52
- f_number: 2.05
- half_field_deg: 70
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 4 aspheric surfaces. The focal
length is 2.52 mm at f/2.05, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.52 | 0.6 | 1.593 / 60.6 | element 1 |
| 2 | 1.8059 | 1.638 | air |  |
| 3 | 3.049 | 1.595 | 1.612 / 58.2 | element 2 |
| 4 | -3.9845 | -0.1 | air |  |
| 5 | infinity | 0.825 | air | stop |
| 6 | -3.2105 | 1.656 | 1.535 / 56 | element 3, asphere |
| 7 | -1.2844 | 0.05 | air | asphere |
| 8 | 3.8784 | 0.5 | 1.616 / 23.5 | element 4, asphere |
| 9 | 1.7422 | 2 | air | asphere |
| 10 | infinity | 0.7 | 1.508 / 64.2 |  |
| 11 | infinity | 0.537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 1.35474 | -2.52290192E-02 | -2.39134656E-02 | 1.14670128E-02 | -8.04972352E-03 | 2.81455615E-03 |
| 7 | -2.06043 | -3.63384084E-03 | -1.83922513E-02 | 6.52269308E-03 | -1.42004621E-03 | 1.88847181E-04 |
| 8 | -67.5013 | -6.24629234E-03 | 1.83490633E-04 | 1.54746317E-03 | -2.65114771E-04 | 1.1494993E-05 |
| 9 | -10.9837 | -2.79000409E-02 | 1.2868396E-02 | -3.26165268E-03 | 6.37467961E-04 | -5.09756469E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.52 | mm | 0.0101 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.92 | mm | 0.0234 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.64 | mm | 0.0451 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
