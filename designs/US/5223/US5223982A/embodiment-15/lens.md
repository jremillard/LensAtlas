# Endoscope objective, 3 elements, 1 mm, f/2.74

- lens: US5223982A/embodiment-15
- source: US5223982A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.74
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.74, with a
half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3276 | 1.883 / 40.78 | element 1 |
| 2 | 0.8369 | 0.819 | air |  |
| 3 | 1.1527 | 0.819 | 1.801 / 34.97 | element 2 |
| 4 | -6.3773 | 0.1556 | air | asphere |
| 5 | infinity | 0.1802 | air | stop |
| 6 | 2.4229 | 0.516 | 1.72916 / 54.68 | element 3, asphere |
| 7 | -16.6121 | 0.0164 | air |  |
| 8 | infinity | 0.5078 | 1.52 / 74 |  |
| 9 | infinity | 0.0246 | air |  |
| 10 | infinity | 0.3276 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.2457 | air |  |
| 12 | infinity | 0.819 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.057219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0 | 2.4824E-02 |
| 6 | 0 | -2.608E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- For an object at infinity the image falls inside the last glass plate. An endoscope works at a
  close object, whose image lies further back. The patent prints no object distance for this
  embodiment.
