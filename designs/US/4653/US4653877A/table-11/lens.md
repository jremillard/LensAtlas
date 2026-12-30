# Telephoto lens with focusing converter 1.6x, 480 mm, f/3.2

- lens: US4653877A/table-11
- source: US4653877A
- example: TABLE 11 and TABLE 1 in text.md
- type: telephoto lens with converter
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 412.71 to 480
- f_number: 3.2
- magnification: 0 and -0.023
- wavelength_um: 0.5876
- reading: AI

## Description

A converter by Nippon Kogaku that stands between a telephoto lens and the camera and makes the focal
length 1.6 times longer. The converter moves to focus, so a lens without its own drive can be
focused by the camera. The first 19 surfaces are the 300 mm f/2 lens, then follow its filter and the
tenth embodiment of the converter. All surfaces are spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d21 | d33 |
|---|---|---|---|---|---|
| 1 | 480 | infinity | 3.2 | 30.45 | 47.307 |
| 2 | 412.71 | 19615.7 | not given | 38.355 | 39.40253 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 443.373 | 14.5 | 1.49782 / 82.3 | element 1 |
| 2 | -745.663 | 0.5 | air |  |
| 3 | 235.41 | 21 | 1.49782 / 82.3 | element 2 |
| 4 | -599.816 | 6.85 | air |  |
| 5 | -527.848 | 6 | 1.7495 / 35.2 | element 3 |
| 6 | 473.787 | 1.7 | air |  |
| 7 | 176.9 | 15 | 1.49782 / 82.3 | element 4 |
| 8 | 558.189 | 102.701 | air |  |
| 9 | 749.672 | 8 | 1.79504 / 28.6 | element 5 |
| 10 | -189.496 | 3.65 | 1.51454 / 54.6 | element 6 |
| 11 | 125.271 | 12 | air |  |
| 12 | -148.765 | 4.8 | 1.4645 / 65.8 | element 7 |
| 13 | 97.985 | 28.388 | air |  |
| 14 | -1754.216 | 1.5 | 1.68893 / 31.1 | element 8 |
| 15 | 110 | 7.75 | 1.6935 / 53.8 | element 9 |
| 16 | -317.94 | 2 | air |  |
| 17 | 169.454 | 2.4 | 1.69895 / 30.1 | element 10 |
| 18 | 113.525 | 8 | 1.6968 / 55.6 | element 11 |
| 19 | -254.06 | 31.504 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.1 |  |
| 21 | infinity | d21 | air |  |
| 22 | 71.7 | 1.3 | 1.84042 / 43.3 | element 12 |
| 23 | 38.824 | 0.5 | air |  |
| 24 | 35.462 | 5 | 1.57501 / 41.5 | element 13 |
| 25 | -67.154 | 1.5 | air |  |
| 26 | -56.993 | 1.5 | 1.84042 / 43.3 | element 14 |
| 27 | 40 | 5 | 1.60342 / 38.1 | element 15 |
| 28 | -51.885 | 3 | air |  |
| 29 | -80.122 | 1.5 | 1.84042 / 43.3 | element 16 |
| 30 | 50 | 5 | 1.60342 / 38.1 | element 17 |
| 31 | -38.302 | 0.2 | air |  |
| 32 | -39.521 | 1.8 | 1.84042 / 43.3 | element 18 |
| 33 | -1323.872 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 480 | mm | 1.92 | printed | TABLE 11 and TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 47.307 | mm | 2.88 | printed | TABLE 11 and TABLE 1 in text.md |
| f_converter | focal length of surfaces 22 to 33 |  | -77.575 | mm | 0.001 | printed | TABLE 11 and TABLE 1 in text.md |
| m_near | magnification | position 2 | -0.023 |  | 0.03 | printed | TABLE 11 and TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the near object the patent prints the image distance 39.403 mm; the last thickness is
  calculated from the printed object distance.
- The table prints the converter only. It stands here behind the 300 mm objective of table 1 with
  its filter (surfaces 20 and 21), as in the examples of the patent. The printed space D_1 counts
  from the filter.
- The printed distance of the image from the converter at infinity, d_0 = 48.95 mm, belongs to the
  objective alone.
- The table was read by an AI from the text of the patent and traced before it was taken.
