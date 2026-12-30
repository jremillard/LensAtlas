# Endoscope objective, 5 elements, focused by moving elements 3 to 5

- lens: US4764001A/comparison-us4059344
- source: US4764001A
- example: Comparison lens from US 4,059,344, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.97974 to 1.0046
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Retrofocus-type objective for
an endoscope". It has 5 elements with spherical surfaces only. The focal length is 0.97974 to 1.0046
mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: not given in the text.
- Field: image heights up to 0.58281.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d5 | d10 | d11 |
|---|---|---|---|---|---|---|
| 1 | 0.97974 | -0.087 | 10.5965 | 0.5616 | 1.3827 | -4.47548e-05 |
| 2 | 0.99984 | -0.475 | 1.56986 | 0.1682 | 1.776 | -5.23766e-05 |
| 3 | 1.0046 | -0.563 | 1.2755 | 0.077 | 1.8673 | -0.0001271181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7033 | 0.2747 | 1.51633 / 64.15 | element 1 |
| 2 | 0.5675 | 0.9851 | air |  |
| 3 | infinity | 0.1688 | air | stop |
| 4 | -2.7559 | 0.471 | 1.6968 / 55.52 | element 2 |
| 5 | -1.3991 | d5 | air |  |
| 6 | 7.7147 | 0.471 | 1.6968 / 55.52 | element 3 |
| 7 | -2.2877 | 0.0784 | air |  |
| 8 | 3.0546 | 0.7849 | 1.6968 / 55.52 | element 4 |
| 9 | -1.1111 | 0.2747 | 1.78472 / 25.71 | element 5 |
| 10 | 16.9937 | d10 | air |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.087 |  | 0.0012 | printed | comparison lens in text.md |
| m_2 | magnification | position 2 | -0.475 |  | 0.0012 | printed | comparison lens in text.md |
| m_3 | magnification | position 3 | -0.563 |  | 0.0012 | printed | comparison lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is not a lens of this patent: the patent prints it for comparison, from US 4,059,344. The
  third position was calculated by the authors of this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
