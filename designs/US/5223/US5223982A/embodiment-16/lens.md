# Endoscope objective, 3 elements, 1 mm, f/2.717

- lens: US5223982A/embodiment-16
- source: US5223982A
- example: Embodiment 16 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.717
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.717, with a
half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3317 | 1.883 / 40.78 | element 1 |
| 2 | 0.9017 | 0.7839 | air |  |
| 3 | 2.117 | 0.8543 | 1.92286 / 21.29 | element 2 |
| 4 | -3.788 | 0.0402 | air | asphere |
| 5 | infinity | 0.4824 | air | stop |
| 6 | 3.0647 | 0.5126 | 1.816 / 46.62 | element 3 |
| 7 | -4.2574 | 0.0201 | air | asphere |
| 8 | infinity | 0.5226 | 1.52 / 74 |  |
| 9 | infinity | 0.0201 | air |  |
| 10 | infinity | 0.3317 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.4322 | air |  |
| 12 | infinity | 0.8342 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.05043915 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0 | -3.9304E-02 |
| 7 | 0 | 1.1972E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
