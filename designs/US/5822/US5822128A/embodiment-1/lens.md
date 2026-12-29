# Projection lens, 5 elements, 22.921 mm, f/3.98

- lens: US5822128A/embodiment-1
- source: US5822128A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.921
- f_number: 3.98
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projection lenses for display elements and
projection systems comprising same". It has 5 elements and 4 aspheric surfaces. The focal length is
22.921 mm at f/3.98, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 847 from surface 1.
- Stop: 42.2 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.6674 | 2 | 1.49084 / 57.07 | element 1, asphere |
| 2 | 20.1085 | 65 | air | asphere |
| 3 | -33 | 5 | 1.49084 / 57.07 | element 2, asphere |
| 4 | -30 | 6 | air | asphere |
| 5 | 124.6687 | 17 | 1.5168 / 64.1 | element 3 |
| 6 | -33.7344 | 10 | air |  |
| 7 | 104.4933 | 1.5 | 1.805189 / 25.35 | element 4 |
| 8 | 26.9614 | 17 | 1.5168 / 64.1 | element 5 |
| 9 | -87.7359 | 46.3758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.1812E-06 | -9.3547E-11 | 2.9535E-12 |
| 2 | 0 | -7.0183E-06 | -7.7641E-09 | 2.8964E-12 |
| 3 | 0 | -7.2215E-07 | -6.4168E-09 | 1.9658E-10 |
| 4 | 0 | 8.9861E-06 | 4.6568E-08 | 1.4711E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.92117 | mm | 0.0917 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent prints its distance behind the first lens as D.
