# Zoom lens for reproduction, magnification -0.1890 to -0.3780

- lens: US5764426A/embodiment-4
- source: US5764426A
- example: Fourth Embodiment in text.md
- type: reproduction zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 42.354 to 65.789
- f_number: 3.81 to 4.78
- magnification: -0.1890 to -0.3780
- wavelength_um: 0.5461
- reading: AI

## Description

A reproduction zoom lens by Nikon Corporation from the patent "Variable focal length optical
system". It has 7 elements with spherical surfaces only. The focal length is 42.354 to 65.789 mm at
f/3.81 to 4.78. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 20.42.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | F-number | d2 | d6 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 42.354 | -0.189 | 2 | 3.81 | 230.2897 | 29.7051 | 28.5829 | 1.200496 |
| 2 | 52.085 | -0.25 | 2 | 4.21 | 235.1693 | 15.2261 | 38.1824 | 1.200498 |
| 3 | 65.789 | -0.378 | 2 | 4.78 | 230 | 2.1 | 56.4779 | 1.200884 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.52428 / 58.8 | plate glass |
| 2 | infinity | d2 | air |  |
| 3 | 217.3806 | 1.2 | 1.80086 / 45.37 | element 1 |
| 4 | 28.4034 | 6.8 | air |  |
| 5 | 34.6976 | 3.4 | 1.76168 / 27.53 | element 2 |
| 6 | 67.6395 | d6 | air |  |
| 7 | 51.1099 | 2.8 | 1.77074 / 46.8 | element 3 |
| 8 | -75.1121 | 0.1 | air |  |
| 9 | 21.2438 | 6.8 | 1.49926 / 82.52 | element 4 |
| 10 | -38.6473 | 2 | 1.80945 / 33.89 | element 5 |
| 11 | 24.6119 | 3.5 | air |  |
| 12 | infinity | 12.57 | air | stop |
| 13 | -465.9257 | 2.75 | 1.79192 / 47.47 | element 6 |
| 14 | -31.6905 | 11 | air |  |
| 15 | -19.5524 | 1.5 | 1.6998 / 55.48 | element 7 |
| 16 | -46.6133 | d16 | air |  |
| 17 | infinity | 0.8 | 1.52428 / 58.8 | plate glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.189 |  | 0.001 | printed | Fourth Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 1.2 | mm | 0.01 | printed | Fourth Embodiment in text.md |
| magnification_2 | magnification | position 2 | -0.25 |  | 0.001 | printed | Fourth Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 1.2 | mm | 0.01 | printed | Fourth Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.378 |  | 0.001 | printed | Fourth Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 1.2 | mm | 0.01 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is 2 mm in front of a fixed glass plate 3 mm thick. The object heights are -108.78,
  -81.06 and -53.55 mm and the image height is 20.42 mm. The printed F-number is that of the lens at
  infinity; the effective F-numbers are 4.47, 5.32 and 6.94.
- The table calls the last variable space D18 and marks it D16 in the surface list. It is the space
  behind surface 16.
- The head of the table prints -0.1790 for the first magnification, the table of the spaces -0.1890.
  The trace gives -0.1890.
- The table was read by an AI from the text of the patent and traced before it was taken.
