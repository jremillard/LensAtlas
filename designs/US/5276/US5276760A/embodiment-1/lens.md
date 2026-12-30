# Zoom lens, 11 elements, -112.213 to 12.534 mm

- lens: US5276760A/embodiment-1
- source: US5276760A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -112.213 to 12.534
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical device for photographing images
formed from optical fiber bundles". It has 11 elements with spherical surfaces only. The focal
length is -112.213 to 12.534 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.2929.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d14 | d17 | d20 | d32 |
|---|---|---|---|---|---|---|
| 1 | -112.213 | 0.37103 | 2.998 | 1.653 | 13.171 | 0.9340019 |
| 2 | 12.534 | 0.37103 | 0.543 | 8.186 | 9.094 | 0.9219999 |
| 3 | 3.825 | 0.37103 | 3.061 | 12.259 | 2.503 | 0.8954269 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.371 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 0.6957 | air |  |
| 3 | infinity | 0.5566 | 1.51633 / 64.15 | plane plate |
| 4 | infinity | 0.0557 | air |  |
| 5 | -56.3034 | 0.9276 | 1.51823 / 58.96 | element 1 |
| 6 | -3.061 | 0.2876 | air |  |
| 7 | 5.2891 | 1.0203 | 1.6223 / 53.2 | element 2 |
| 8 | -5.2891 | 0.5102 | air |  |
| 9 | -6.6981 | 0.8255 | 1.74 / 28.29 | element 3 |
| 10 | 2.2299 | 1.6882 | 1.53256 / 45.91 | element 4 |
| 11 | -8.9094 | 2.1984 | air |  |
| 12 | -17.3922 | 1.3728 | 1.53256 / 45.91 | element 5 |
| 13 | -5.1963 | 0.4545 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 15.0751 | 3.6083 | 1.51633 / 64.15 | element 6 |
| 16 | -15.0751 | 1.8552 | 1.5927 / 35.29 | element 7 |
| 17 | infinity | d17 | air |  |
| 18 | -50.4188 | 0.9276 | 1.6968 / 55.52 | element 8 |
| 19 | 3.8383 | 1.3914 | 1.834 / 37.16 | element 9 |
| 20 | 7.1823 | d20 | air |  |
| 21 | 18.8448 | 2.7828 | 1.6968 / 55.52 | element 10 |
| 22 | -7.5607 | 0.9276 | 1.834 / 37.16 | element 11 |
| 23 | -25.0522 | 17.8838 | air |  |
| 24 | infinity | 1.8552 | air |  |
| 25 | infinity | 20.3141 | 1.54869 / 45.55 | plane plate |
| 26 | infinity | 0.0928 | air |  |
| 27 | infinity | 0.9276 | 1.52287 / 59.9 | plane plate |
| 28 | infinity | 5.4727 | air |  |
| 29 | infinity | 1.3914 | 1.51633 / 64.15 | plane plate |
| 30 | infinity | 10.1014 | air |  |
| 31 | infinity | 0.371 | 1.51633 / 64.15 | plane plate |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -112.213 | mm | 0.449 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.534 | mm | 0.0501 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 3.825 | mm | 0.0153 | printed | Embodiment 1 in text.md |
| f_III | focal length of the third lens unit, surfaces 18 to 20 |  | -10.77 | mm | 0.02 | printed | text behind the table of Embodiment 1 |
| f_IV | focal length of the surfaces behind space 20 |  | 19.66 | mm | 0.02 | printed | text behind the table of Embodiment 1 |
| m_1 | magnification | position 1 | -7.733 |  | 0.039 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_2 | magnification | position 2 | -12.45 |  | 0.062 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |
| m_3 | magnification | position 3 | -20 |  | 0.1 | printed | product of the magnifications β_12, β_3 and β_4 behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Optics between a fiber bundle and a camera. The patent scales everything so that the distance from
  the object to the image is 100. The table gives this distance at all three positions within 0.05.
- Misprint corrected: the index of the glass of surface 21 is printed as 1.696 and taken as 1.6968,
  as for the same glass (Abbe number 55.52) elsewhere in the table. Only so do the three focal
  lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
