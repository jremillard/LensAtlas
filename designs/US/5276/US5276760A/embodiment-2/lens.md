# Zoom lens, 14 elements, 2.829 to 45.54 mm

- lens: US5276760A/embodiment-2
- source: US5276760A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.829 to 45.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical device for photographing images
formed from optical fiber bundles". It has 14 elements with spherical surfaces only. The focal
length is 2.829 to 45.54 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.768.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d13 | d16 | d21 | d32 |
|---|---|---|---|---|---|---|
| 1 | 45.54 | 0.42162 | 3.348 | 5.719 | 11.077 | 19.10221 |
| 2 | 6.953 | 0.42162 | 0.53 | 12.703 | 6.912 | 19.08961 |
| 3 | 2.829 | 0.42162 | 2.566 | 16.438 | 1.14 | 19.06944 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.0614 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 2.6111 | air |  |
| 3 | -5.0693 | 0.5625 | 1.78472 / 25.71 | element 1 |
| 4 | 9.3861 | 2.1653 | 1.53113 / 62.44 | element 2 |
| 5 | -4.165 | 0.1698 | air |  |
| 6 | 246.5711 | 1.0826 | 1.713 / 53.84 | element 3 |
| 7 | -9.5548 | 0.1592 | air |  |
| 8 | 5.3283 | 1.4117 | 1.713 / 53.84 | element 4 |
| 9 | 8.3384 | 0.1061 | air |  |
| 10 | 3.8773 | 1.3692 | 1.713 / 53.84 | element 5 |
| 11 | 10.5833 | 0.5944 | 1.5927 / 35.29 | element 6 |
| 12 | 2.3585 | 3.4177 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 15.4576 | 3.1264 | 1.48749 / 70.2 | element 7 |
| 15 | -18.3761 | 2.1018 | 1.5927 / 35.29 | element 8 |
| 16 | infinity | d16 | air |  |
| 17 | 171.6296 | 2.1228 | 1.834 / 37.16 | element 9 |
| 18 | -6.2371 | 1.0614 | 1.6968 / 55.52 | element 10 |
| 19 | 9.2109 | 1.2737 | air |  |
| 20 | -5.0872 | 1.2206 | 1.6968 / 55.52 | element 11 |
| 21 | -8.7247 | d21 | air |  |
| 22 | 50.5648 | 1.5585 | 1.6968 / 55.52 | element 12 |
| 23 | -16.9216 | 0.2123 | air |  |
| 24 | 14.8884 | 3.5324 | 1.6968 / 55.52 | element 13 |
| 25 | -11.1969 | 3.738 | 1.834 / 37.16 | element 14 |
| 26 | 16.0921 | 5.2997 | air |  |
| 27 | infinity | 17.5027 | 1.54869 / 45.55 | plane plate |
| 28 | infinity | 0.1061 | air |  |
| 29 | infinity | 1.0614 | 1.52287 / 59.9 | plane plate |
| 30 | infinity | 0.1061 | air |  |
| 31 | infinity | 1.5921 | 1.51633 / 64.15 | plane plate |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.54 | mm | 0.182 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 6.953 | mm | 0.0278 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 2.829 | mm | 0.0113 | printed | Embodiment 2 in text.md |
| f_III | focal length of the third lens unit, surfaces 17 to 21 |  | -10.459 | mm | 0.02 | printed | text behind the table of Embodiment 2 |
| f_IV | focal length of the surfaces behind space 21 |  | 16.526 | mm | 0.02 | printed | text behind the table of Embodiment 2 |
| m_1 | magnification | position 1 | -7.726 |  | 0.039 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_2 | magnification | position 2 | -12.9 |  | 0.064 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_3 | magnification | position 3 | -20 |  | 0.1 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Optics between a fiber bundle and a camera. The patent scales everything so that the distance from
  the object to the image is 100. The table gives this distance at all three positions within 0.05.
- Misprint corrected: radius 20 is printed as -5.0772 and taken as -5.0872. With it the three focal
  lengths follow within 0.04 %, the focal length of the third lens unit is -10.459, as printed
  (-10.430 with the printed radius), and the distance from object to image stays 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
