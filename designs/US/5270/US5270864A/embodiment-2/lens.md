# Zoom copying lens, 5 elements, 177.8 to 201 mm, f/8

- lens: US5270864A/embodiment-2
- source: US5270864A
- example: Embodiment 2 in text.md
- type: zoom copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 177.8 to 201
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom copying lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use in
copying apparatus". It has 5 elements with spherical surfaces only. The focal length is 177.8 to 201
mm at f/8. The table gives 5 positions.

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
| 1 | 177.8 | -0.5 | 504.405894 | 21.12 | 4.46 | 10.87 | 242.0847 |
| 2 | 194.55 | -0.6991 | 456.589046 | 8.49 | 4.71 | 3.41 | 309.6874 |
| 3 | 201 | -1 | 390.808774 | 4 | 4.8 | 0.8 | 382.4777 |
| 4 | 195.07 | -1.4093 | 318.144413 | 7.86 | 4.72 | 3.45 | 448.712 |
| 5 | 177.8 | -2 | 239.377123 | 20.05 | 4.49 | 11.82 | 507.0479 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -212 | 4 | 1.67 / 39.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 46.33 | 5.7 | 1.7495 / 50 | element 2 |
| 4 | 153.89 | 8.1 | air |  |
| 5 | -148.46 | 3.2 | 1.6259 / 35.7 | element 3 |
| 6 | 41.45 | d6 | air |  |
| 7 | 71.82 | 4.5 | 1.7883 / 47.3 | element 4 |
| 8 | -118.27 | d8 | air |  |
| 9 | 115 | 3.5 | 1.671 / 51.7 | element 5 |
| 10 | 73.7 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 177.8 | mm | 0.711 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 201 | mm | 0.804 | printed | Embodiment 2 in text.md |
| f_5 | focal length | position 5 | 177.8 | mm | 0.711 | printed | Embodiment 2 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.5 |  | 0.005 | printed | Table 2 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 1 |  | 0.01 | printed | Table 2 in text.md |
| m_5 | magnification, absolute value, object at the given distance | position 5 | 2 |  | 0.02 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed; it is calculated from the magnification. The table prints
  -0.5 to -2.0 for the first and the last position, and in the middle the focal length is longest,
  which is magnification -1. The distance from object to image is then the same at these positions,
  811.9 mm. For the other positions the object distance that gives the same length was taken.
- Misprint corrected: the space d6 of position 4 is printed as 7.72 and taken as 4.72; the other
  positions have 4.46 to 4.80.
- The table was read by an AI from the text of the patent and traced before it was taken.
