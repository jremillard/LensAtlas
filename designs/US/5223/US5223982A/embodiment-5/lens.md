# Endoscope objective, 3 elements, 1 mm, f/2.483

- lens: US5223982A/embodiment-5
- source: US5223982A
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.483
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 1 aspheric surface. The focal length is 1 mm at f/2.483.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.6667 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3333 | 0.5 | 1.51633 / 64.15 | element 1 |
| 2 | 1.0267 | 1.1018 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 2.6261 | 1.8908 | 1.72916 / 54.68 | element 2 |
| 5 | -1.8039 | 0.277 | air |  |
| 6 | 1.601 | 2.0845 | 1.51633 / 64.15 | element 3, asphere |
| 7 | infinity | 0.006756984 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.9548E-02 | -5.1667E-02 | 2.6459E-02 | 3.9158E-02 | -3.4342E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.0167 for the height of the image, but no angle.
- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
