# Endoscope objective, 3 elements, 1 mm, f/2.881

- lens: US5223982A/embodiment-18
- source: US5223982A
- example: Embodiment 18 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.881
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.881, with a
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
| 1 | infinity | 0.2865 | 1.883 / 40.78 | element 1 |
| 2 | 1.1064 | 0.7092 | air | asphere |
| 3 | 1.4467 | 0.7163 | 1.883 / 40.78 | element 2, asphere |
| 4 | -1.9231 | 0.3582 | air |  |
| 5 | infinity | 0.0215 | air | stop |
| 6 | 5.5434 | 0.4441 | 1.72916 / 54.68 | element 3 |
| 7 | -2.4913 | 0.0143 | air |  |
| 8 | infinity | 0.4441 | 1.52 / 74 |  |
| 9 | infinity | 0.0215 | air |  |
| 10 | infinity | 0.2865 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.351 | air |  |
| 12 | infinity | 0.7163 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.0597271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 2 | 0 | -5.9647E-02 | 2.0602E-01 | 4.105E-01 | 1.6288E-01 |
| 3 | 0 | -1.9702E-01 | -1.3203E-02 | 7.2757E-02 | -1.4645E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
