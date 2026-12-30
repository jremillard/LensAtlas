# Macro lens, 12 elements, 13.875 to 71.709 mm, f/2.06

- lens: US6124990A/working-example-2
- source: US6124990A
- example: TABLES 2A and 2B in text.md
- type: macro lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13.875 to 71.709
- f_number: 2.06
- magnification: 0, -0.5 and -1
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Nikon Corporation from the patent "Close-up photographing lens". It has 12 elements
with spherical surfaces only. The focal length is 13.875 to 71.709 mm at f/2.06. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane: 9.883 behind surface 22, printed as BF. It stays there at all positions.

| position | focal length | object distance | F-number | d6 | d12 | d22 |
|---|---|---|---|---|---|---|
| 1 | 13.875 | infinity | 2.06 | 3.35064 | 0.25316 | 9.883 |
| 2 | 22.609 | 34.6955 | not given | 1.78035 | 9.67493 | 9.883433 |
| 3 | 71.709 | 21.5388 | not given | 1.51596 | 18.76677 | 9.883699 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.9194 | 0.765 | 1.7725 / 49.61 | element 1 |
| 2 | -609.8928 | 0.735 | air |  |
| 3 | 7.1776 | 0.825 | 1.7725 / 49.61 | element 2 |
| 4 | 7.0257 | 0.5925 | air |  |
| 5 | 6.3855 | 0.795 | 1.84666 / 23.83 | element 3 |
| 6 | 4.8104 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | -5.3512 | 0.9 | 1.69895 / 30.05 | element 4 |
| 9 | 17.4473 | 1.4 | 1.8061 / 40.73 | element 5 |
| 10 | -8.9946 | 0.075 | air |  |
| 11 | 226.0368 | 0.9 | 1.7725 / 49.61 | element 6 |
| 12 | -11.4182 | d12 | air |  |
| 13 | -32.15 | 0.5 | 1.6516 / 58.44 | element 7 |
| 14 | 23.9761 | 0.5 | air |  |
| 15 | -13.3858 | 0.5 | 1.72 / 50.35 | element 8 |
| 16 | 21 | 0.7 | 1.84666 / 23.83 | element 9 |
| 17 | 23.8358 | 0.75 | air |  |
| 18 | -152.5408 | 0.75 | 1.84666 / 23.83 | element 10 |
| 19 | 18.0503 | 1.8 | 1.7859 / 43.93 | element 11 |
| 20 | -10.4551 | 0.075 | air |  |
| 21 | 12.7879 | 1.62 | 1.713 / 53.93 | element 12 |
| 22 | -65.1968 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.875 | mm | 0.0555 | printed | TABLES 2A and 2B in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.883 | mm | 0.01 | printed | TABLES 2A and 2B in text.md |
| m_2 | magnification | position 2 | -0.5 |  | 0.004 | printed | TABLE 2B in text.md |
| m_3 | magnification | position 3 | -1 |  | 0.004 | printed | TABLE 2B in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 6 |  | 40.0 | mm | 0.32 | printed | TABLE 2C in text.md |
| fg2 | focal length of lens group 2, surfaces 8 to 12 |  | 15.66 | mm | 0.125 | printed | TABLE 2C in text.md |
| fgL | focal length of the lens groups behind the second one, surfaces 13 to 22 |  | 19.054 | mm | 0.152 | printed | TABLE 2C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 looks to infinity, position 2 takes the object at half size, position 3 at full size
  (1:1). The picture stays in its place.
- A macro lens for electronic cameras: the light reaches the sensor nearly parallel to the axis.
- The index at the g line (435.8 nm) is printed too; it is in text.md.
- The radius of surface 11 is printed as 22.60368, with one decimal more than all others. Used here:
  226.0368. The focal length, the back focus, f2 = 15.660 and both magnifications then follow
  exactly.
- The Abbe number of surface 9 is printed as 4073: 40.73.
- The table was read by an AI from the text of the patent and traced before it was taken.
