# Zoom copying lens, 5 elements, 189.7 to 199.7 mm, f/8

- lens: US5270864A/embodiment-9
- source: US5270864A
- example: Embodiment 9 in text.md
- type: zoom copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 189.7 to 199.7
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom copying lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use in
copying apparatus". It has 5 elements with spherical surfaces only. The focal length is 189.7 to
199.7 mm at f/8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d2 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 199.7 | -1 | 390.059082 | 1 | 3 | 374.74 |
| 2 | 193.73 | -1.4101 | 318.404827 | 4.89 | 7.1 | 438.4042 |
| 3 | 189.7 | -0.64 | 470.606043 | 7.93 | 9.67 | 280.5939 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -177.5 | 4 | 1.5955 / 39.2 | element 1 |
| 2 | -600 | d2 | air |  |
| 3 | 48.58 | 10 | 1.72 / 50.3 | element 2 |
| 4 | 149.55 | 4.6 | air |  |
| 5 | -168.57 | 3.8 | 1.5927 / 35.5 | element 3 |
| 6 | 43.8 | 6.2 | air |  |
| 7 | 83.41 | 8.5 | 1.765 / 46.3 | element 4 |
| 8 | -118.12 | d8 | air |  |
| 9 | 138.39 | 3.7 | 1.6129 / 37 | element 5 |
| 10 | 83.15 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 199.7 | mm | 0.799 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 189.7 | mm | 0.759 | printed | Embodiment 9 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1 |  | 0.01 | printed | Table 9 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.64 |  | 0.0064 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed; it is calculated from the magnification. The table prints -1
  to -0.64 for the first and the last position. The distance from object to image is then the same
  at these positions, 809.6 mm. For the other position the object distance that gives the same
  length was taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
