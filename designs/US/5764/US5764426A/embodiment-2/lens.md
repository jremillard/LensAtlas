# Zoom lens for reproduction, magnification -0.1890 to -0.3780

- lens: US5764426A/embodiment-2
- source: US5764426A
- example: Second Embodiment in text.md
- type: reproduction zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 42.322 to 65.395
- f_number: 3.77 to 4.73
- magnification: -0.1890 to -0.3780
- wavelength_um: 0.5461
- reading: AI

## Description

A reproduction zoom lens by Nikon Corporation from the patent "Variable focal length optical
system". It has 7 elements with spherical surfaces only. The focal length is 42.322 to 65.395 mm at
f/3.77 to 4.73. The table gives 3 positions.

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
| 1 | 42.322 | -0.189 | 2 | 3.77 | 233.0212 | 28.9529 | 24.5754 | 1.199737 |
| 2 | 51.919 | -0.25 | 2 | 4.17 | 237.9157 | 14.7269 | 33.9067 | 1.199624 |
| 3 | 65.395 | -0.378 | 2 | 4.73 | 232.9998 | 1.8 | 51.7493 | 1.199009 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.52428 / 58.8 | plate glass |
| 2 | infinity | d2 | air |  |
| 3 | -774.2855 | 1.2 | 1.80832 / 46.51 | element 1 |
| 4 | 30.6267 | 5 | air |  |
| 5 | 37.3384 | 3.4 | 1.72311 / 29.5 | element 2 |
| 6 | 130.2154 | d6 | air |  |
| 7 | 54.7353 | 2.5 | 1.80832 / 46.51 | element 3 |
| 8 | -78.2626 | 0.1 | air |  |
| 9 | 20.7766 | 7.25 | 1.49926 / 82.52 | element 4 |
| 10 | -38.2768 | 2 | 1.81184 / 33.27 | element 5 |
| 11 | 22.6357 | 4 | air |  |
| 12 | infinity | 11 | air | stop |
| 13 | -416.0174 | 3 | 1.80832 / 46.51 | element 6 |
| 14 | -33.5784 | 15.5 | air |  |
| 15 | -21.657 | 1.5 | 1.62286 / 60.35 | element 7 |
| 16 | -56.6042 | d16 | air |  |
| 17 | infinity | 0.8 | 1.52428 / 58.8 | plate glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.189 |  | 0.001 | printed | Second Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 1.2 | mm | 0.01 | printed | Second Embodiment in text.md |
| magnification_2 | magnification | position 2 | -0.25 |  | 0.001 | printed | Second Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 1.2 | mm | 0.01 | printed | Second Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.378 |  | 0.001 | printed | Second Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 1.2 | mm | 0.01 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is 2 mm in front of a fixed glass plate 3 mm thick. The object heights are -109.54,
  -81.28 and -53.58 mm and the image height is 20.42 mm. The printed F-number is that of the lens at
  infinity; the effective F-numbers are 4.47, 5.33 and 6.99.
- The table calls the last variable space D18 and marks it D16 in the surface list. It is the space
  behind surface 16.
- The head of the table prints -0.1790 for the first magnification, the table of the spaces -0.1890.
  The trace gives -0.1890.
- The table was read by an AI from the text of the patent and traced before it was taken.
