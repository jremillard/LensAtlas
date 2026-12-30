# Endoscope objective, 6 elements, 1 mm

- lens: US4764001A/embodiment-2
- source: US4764001A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.058 to -0.566

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Retrofocus-type objective for
an endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: 0.4301 mm diameter at the stop.
- Field: image heights up to 0.5483.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | magnification | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | not given | 14.2045 | -0.058 | 0.7102 | 0.2273 | -0.006503 |
| 2 | 1 | 1.53409 | -0.566 | 0.1705 | 0.767 | -0.006539 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8409 | 0.1988 | 1.51633 / 64.15 | element 1 |
| 2 | 0.3615 | 0.4257 | air |  |
| 3 | infinity | 0.1705 | air | stop |
| 4 | -1.0429 | 0.4372 | 1.51633 / 64.15 | element 2 |
| 5 | -0.6563 | d5 | air |  |
| 6 | 2.4944 | 1.0228 | 1.51633 / 64.15 | element 3 |
| 7 | -2.2139 | 0.1763 | air |  |
| 8 | 1.4502 | 1.2104 | 1.51633 / 64.15 | element 4 |
| 9 | -0.9766 | 0.5683 | 1.84666 / 23.78 | element 5 |
| 10 | 3.6813 | d10 | air |  |
| 11 | 2.7899 | 0.4207 | 1.51633 / 64.15 | element 6 |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 1 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| m_1 | magnification | position 1 | -0.058 |  | 0.0005 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification | position 2 | -0.566 |  | 0.0005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints the numerical aperture 0.00985 without saying where. It fits the
  object side of position 1. The diameter of the stop was calculated from it.
- The lens focuses by moving elements 3 to 5. The printed focal length 1 is that of position 2, the
  near object.
- The paraxial image lies at the flat last surface or just in front of it, so the last thickness is
  negative.
