# Zoom copying lens, 5 elements, 176.1 to 198.9 mm, f/8

- lens: US5270864A/embodiment-1
- source: US5270864A
- example: Embodiment 1 in text.md
- type: zoom copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 176.1 to 198.9
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom copying lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use in
copying apparatus". It has 5 elements with spherical surfaces only. The focal length is 176.1 to
198.9 mm at f/8. The table gives 5 positions.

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

| position | focal length | magnification | object distance | d2 | d6 | d8 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 176.1 | -0.5 | 502.62188 | 18.82 | 6.6 | 10.73 | 238.6094 |
| 2 | 192.55 | -0.7001 | 455.866062 | 5.61 | 6.86 | 4.26 | 304.7765 |
| 3 | 198.9 | -1 | 391.248577 | 1 | 6.95 | 2 | 376.174 |
| 4 | 192.98 | -1.4107 | 318.397364 | 5.28 | 6.87 | 4.1 | 442.7252 |
| 5 | 176.1 | -2 | 238.553695 | 18.82 | 6.6 | 10.73 | 502.6776 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -187.45 | 3 | 1.67 / 39.2 | element 1 |
| 2 | -1000 | d2 | air |  |
| 3 | 41.37 | 7.5 | 1.717 / 47.9 | element 2 |
| 4 | 147.76 | 3.1 | air |  |
| 5 | -206.15 | 3.4 | 1.6129 / 37 | element 3 |
| 6 | 37.85 | d6 | air |  |
| 7 | 76.03 | 6.4 | 1.7725 / 49.8 | element 4 |
| 8 | -123.77 | d8 | air |  |
| 9 | 107.6 | 4 | 1.67 / 39.2 | element 5 |
| 10 | 66.49 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 176.1 | mm | 0.704 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 198.9 | mm | 0.796 | printed | Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 176.1 | mm | 0.704 | printed | Embodiment 1 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.5 |  | 0.005 | printed | Table 1 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 1 |  | 0.01 | printed | Table 1 in text.md |
| m_5 | magnification, absolute value, object at the given distance | position 5 | 2 |  | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed; it is calculated from the magnification. The table prints
  -0.5 to -2.0 for the first and the last position, and in the middle the focal length is longest,
  which is magnification -1. The distance from object to image is then the same at these positions,
  804.8 mm. For the other positions the object distance that gives the same length was taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
