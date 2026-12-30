# Endoscope objective, 5 elements, 1 mm, f/2.2

- lens: US5087989A/embodiment-7
- source: US5087989A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 60
- magnification: -0.05747
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 5 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.2, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.276 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8025 | 0.6104 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7544 | 1.1784 | air |  |
| 3 | infinity | 0.0678 | air | stop |
| 4 | -5.4894 | 0.6699 | 1.72916 / 54.68 | element 2 |
| 5 | -1.5687 | 0.1356 | air |  |
| 6 | 32.5769 | 0.5425 | 1.84666 / 23.78 | element 3 |
| 7 | 2.0365 | 1.492 | 1.72916 / 54.68 | element 4 |
| 8 | -2.6177 | 0.3391 | air |  |
| 9 | 2.398 | 2.7825 | 1.56384 / 60.69 | element 5, asphere |
| 10 | infinity | 8.816331e-05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.7089E-02 | -1.6871E-02 | 3.2216E-03 |
| 9 | -2.4442 | -8.829E-03 | 7.3299E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 60.0 deg | 1.43 | mm | 0.0286 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
