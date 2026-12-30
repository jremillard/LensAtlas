# Macro lens, 12 elements, 18.5 to 115.17 mm, f/2.06

- lens: US6124990A/working-example-1
- source: US6124990A
- example: TABLES 1A and 1B in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 18.5 to 115.17
- f_number: 2.06
- magnification: 0, -0.5 and -1
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Nikon Corporation from the patent "Close-up photographing lens". It has 12 elements
with spherical surfaces only. The focal length is 18.5 to 115.17 mm at f/2.06. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.
- Image plane: 13.947 behind surface 22, printed as BF. It stays there at all positions.

| position | focal length | object distance | F-number | d6 | d12 | d22 |
|---|---|---|---|---|---|---|
| 1 | 18.5 | infinity | 2.06 | 4.5872 | 0.12323 | 13.947 |
| 2 | 30.959 | 47.5203 | not given | 2.53692 | 13.43017 | 13.94679 |
| 3 | 115.17 | 29.7697 | not given | 2.39567 | 26.38398 | 13.94655 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.8971 | 1.02 | 1.7859 / 43.93 | element 1 |
| 2 | -367.6468 | 0.98 | air |  |
| 3 | 10.1979 | 1.1 | 1.7859 / 43.93 | element 2 |
| 4 | 10.2311 | 0.79 | air |  |
| 5 | 9.3087 | 1.06 | 1.84666 / 23.83 | element 3 |
| 6 | 6.8374 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | -7.0009 | 1.2 | 1.69895 / 30.05 | element 4 |
| 9 | 29.0449 | 1.74 | 1.8061 / 40.73 | element 5 |
| 10 | -11.9486 | 0.1 | air |  |
| 11 | -1929.2922 | 1.15 | 1.7859 / 43.93 | element 6 |
| 12 | -14.5691 | d12 | air |  |
| 13 | -38.3183 | 1 | 1.6516 / 58.44 | element 7 |
| 14 | 129.8027 | 0.55 | air |  |
| 15 | -17.8477 | 1 | 1.7725 / 49.61 | element 8 |
| 16 | 28 | 1.1 | 1.84666 / 23.83 | element 9 |
| 17 | 31.7811 | 1 | air |  |
| 18 | -63.1429 | 1 | 1.84666 / 23.83 | element 10 |
| 19 | 29.1006 | 2.4 | 1.7859 / 43.93 | element 11 |
| 20 | -13.9472 | 0.1 | air |  |
| 21 | 18.7845 | 2.16 | 1.6968 / 55.48 | element 12 |
| 22 | -48.339 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLES 1A and 1B in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.947 | mm | 0.01 | printed | TABLES 1A and 1B in text.md |
| m_2 | magnification | position 2 | -0.5 |  | 0.004 | printed | TABLE 1B in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.004 | printed | TABLE 1B in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 6 |  | 56.306 | mm | 0.45 | printed | TABLE 1C in text.md |
| fg2 | focal length of lens group 2, surfaces 8 to 12 |  | 21.96 | mm | 0.176 | printed | TABLE 1C in text.md |
| fgL | focal length of the lens groups behind the second one, surfaces 13 to 22 |  | 25.406 | mm | 0.203 | printed | TABLE 1C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 looks to infinity, position 2 takes the object at half size, position 3 at full size
  (1:1). The picture stays in its place.
- A macro lens for electronic cameras: the light reaches the sensor nearly parallel to the axis.
- The index at the g line (435.8 nm) is printed too; it is in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
