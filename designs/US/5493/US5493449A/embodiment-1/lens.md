# Copying lens, 4 elements, 10 mm, f/4.8

- lens: US5493449A/embodiment-1
- source: US5493449A
- example: Embodiment 1, table 1 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4.8
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Imagery lens system". It has 4
elements with spherical surfaces only. The focal length is 10 mm at f/4.8, with a half field of 16.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.11285 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8905 | 0.9051 | 1.7725 / 49.6 | element 1 |
| 2 | -41.1837 | 0.3494 | air |  |
| 3 | -8.3806 | 0.2548 | 1.64769 / 33.9 | element 2 |
| 4 | 5.1568 | 0.1917 | air |  |
| 5 | -8.4793 | 0.2596 | 1.61293 / 36.9 | element 3 |
| 6 | 4.2569 | 0.2257 | air |  |
| 7 | 7.2747 | 1.2546 | 1.7725 / 49.6 | element 4 |
| 8 | -4.8949 | 8.41676 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Embodiment 1, table 1 in text.md |
| f1 | focal length of the first lens, surfaces 1 to 2 |  | 4.6422 | mm | 0.005 | printed | printed ratio f1/f behind the table |
| f4 | focal length of the fourth lens, surfaces 7 to 8 |  | 3.966 | mm | 0.005 | printed | printed ratio f4/f behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third and the fourth lens. The place in this space is
  not printed.
- The patent gives F/4.8 and half the field angle of 16.3 degrees for all embodiments, and the
  magnification -0.126 of use. Here the object is far away.
- Misprint corrected: the index of the first lens is printed as 1.72250 and taken as 1.77250, the
  glass with the same Abbe number 49.6 in the other lenses. Then the focal length is 10.006 (printed
  10) instead of 11.35, and that of the first lens is 4.642, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
