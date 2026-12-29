# Endoscope objective, 3 elements, 1 mm, f/2.65

- lens: US5223982A/embodiment-1
- source: US5223982A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.65
- half_field_deg: not given
- magnification: -0.0684
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.65. It is
used at a magnification of -0.0684.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.8169 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.3558 | 0.5181 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.8152 | 0.7761 | air |  |
| 3 | infinity | 0.001 | air | stop |
| 4 | 3.9092 | 2.0862 | 1.72916 / 54.68 | element 2 |
| 5 | -1.7392 | 0.2591 | air |  |
| 6 | 1.6792 | 2.7813 | 1.51633 / 64.15 | element 3, asphere |
| 7 | infinity | 0.0234435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.958E-02 | -2.953E-03 | -1.9633E-03 | 0 | 0 |
| 6 | 0 | -6.0922E-02 | -9.1382E-03 | 4.7341E-03 | 4.2571E-03 | -4.9067E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
