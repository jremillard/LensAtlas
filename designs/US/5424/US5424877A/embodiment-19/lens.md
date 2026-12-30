# Endoscope objective, 6 elements, 1 mm, f/7

- lens: US5424877A/embodiment-19
- source: US5424877A
- example: Embodiment 19, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.9928 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.8543.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2698 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.0899 | air |  |
| 3 | 4.9254 | 0.1799 | 1.78472 / 25.71 | element 1, asphere |
| 4 | 0.5414 | 0.2698 | air |  |
| 5 | infinity | 1.3427 | 1.788 / 47.38 |  |
| 6 | infinity | 3.1177 | 1.788 / 47.38 | element 2, stop |
| 7 | -1.9838 | 0.0899 | air |  |
| 8 | 28.589 | 1.268 | 1.51633 / 64.15 | element 3 |
| 9 | -1.446 | 0.9263 | 1.84666 / 23.78 | element 4 |
| 10 | -3.6133 | 0.1799 | air |  |
| 11 | 7.2932 | 0.6115 | 1.78472 / 25.68 | element 5 |
| 12 | 1.5126 | 1.1511 | 1.85026 / 32.28 | element 6 |
| 13 | 10.125 | 2.93704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.289E-02 | -1.3021E-03 | 9.7914E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
