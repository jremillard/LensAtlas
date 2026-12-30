# Zoom lens, 12 elements, -389.004 to 9.032 mm

- lens: US5276760A/embodiment-3
- source: US5276760A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -389.004 to 9.032
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical device for photographing images
formed from optical fiber bundles". It has 12 elements with spherical surfaces only. The focal
length is -389.004 to 9.032 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.2529.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d14 | d17 | d20 | d31 |
|---|---|---|---|---|---|---|
| 1 | -389.004 | 0.66554 | 2.388 | 9.024 | 12.444 | 19.52101 |
| 2 | 9.032 | 0.66554 | 0.53 | 14.326 | 9.001 | 19.5212 |
| 3 | 2.89 | 0.66554 | 2.991 | 17.921 | 2.945 | 19.52733 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4337 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 0.3253 | air |  |
| 3 | infinity | 0.6506 | 1.54869 / 45.55 | plane plate |
| 4 | infinity | 0.3253 | air |  |
| 5 | -65.8156 | 1.0843 | 1.51823 / 58.96 | element 1 |
| 6 | -3.5782 | 0.3361 | air |  |
| 7 | 6.1827 | 1.1927 | 1.6223 / 53.2 | element 2 |
| 8 | -6.1827 | 0.5964 | air |  |
| 9 | -7.8297 | 0.965 | 1.74 / 28.29 | element 3 |
| 10 | 2.612 | 1.9734 | 1.53256 / 45.91 | element 4 |
| 11 | -10.4147 | 2.5698 | air |  |
| 12 | -20.3988 | 1.6048 | 1.53256 / 45.91 | element 5 |
| 13 | -6.0742 | 0.5313 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 15.9464 | 3.2504 | 1.51633 / 64.15 | element 6 |
| 16 | -15.4875 | 2.085 | 1.5927 / 35.29 | element 7 |
| 17 | infinity | d17 | air |  |
| 18 | -10.5871 | 2.1686 | 1.834 / 37.16 | element 8 |
| 19 | -4.4433 | 1.0843 | 1.6968 / 55.52 | element 9 |
| 20 | 12.5152 | d20 | air |  |
| 21 | 37.2411 | 2.1686 | 1.6968 / 55.52 | element 10 |
| 22 | -20.5354 | 0.2169 | air |  |
| 23 | 12.7862 | 3.6463 | 1.6968 / 55.52 | element 11 |
| 24 | -12.8368 | 3.9289 | 1.834 / 37.16 | element 12 |
| 25 | 13.1533 | 4.013 | air |  |
| 26 | infinity | 17.88 | 1.54869 / 45.55 | plane plate |
| 27 | infinity | 0.1084 | air |  |
| 28 | infinity | 1.0843 | 1.52287 / 59.9 | plane plate |
| 29 | infinity | 0.1084 | air |  |
| 30 | infinity | 1.6264 | 1.51633 / 64.15 | plane plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -389.004 | mm | 1.56 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 9.032 | mm | 0.0361 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 2.89 | mm | 0.0116 | printed | Embodiment 3 in text.md |
| f_III | focal length of the third lens unit, surfaces 18 to 20 |  | -9.3037 | mm | 0.02 | printed | text behind the table of Embodiment 3 |
| f_IV | focal length of the surfaces behind space 20 |  | 15.9608 | mm | 0.02 | printed | text behind the table of Embodiment 3 |
| m_1 | magnification | position 1 | -7.726 |  | 0.039 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_2 | magnification | position 2 | -12.2 |  | 0.061 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_3 | magnification | position 3 | -20 |  | 0.1 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Optics between a fiber bundle and a camera. The patent scales everything so that the distance from
  the object to the image is 100. The table gives this distance at all three positions within 0.05.
- The table was read by an AI from the text of the patent and traced before it was taken.
