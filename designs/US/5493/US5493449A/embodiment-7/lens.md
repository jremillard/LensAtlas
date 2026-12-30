# Copying lens, 4 elements, 10 mm, f/4.8

- lens: US5493449A/embodiment-7
- source: US5493449A
- example: Embodiment 7, table 7 in text.md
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
- Stop: 0.09695 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2494 | 0.8312 | 1.76883 / 50.8 | element 1 |
| 2 | -39.4459 | 0.1622 | air |  |
| 3 | -14.3268 | 0.2425 | 1.587 / 50.7 | element 2 |
| 4 | 4.154 | 0.1939 | air |  |
| 5 | -8.749 | 0.2424 | 1.74013 / 29.2 | element 3 |
| 6 | 3.499 | 0.1939 | air |  |
| 7 | 5.8202 | 1.455 | 1.79999 / 43.7 | element 4 |
| 8 | -5.6145 | 8.278883 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Embodiment 7, table 7 in text.md |
| f1 | focal length of the first lens, surfaces 1 to 2 |  | 3.9406 | mm | 0.005 | printed | printed ratio f1/f behind the table |
| f4 | focal length of the fourth lens, surfaces 7 to 8 |  | 3.7864 | mm | 0.005 | printed | printed ratio f4/f behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third and the fourth lens. The place in this space is
  not printed.
- The patent gives F/4.8 and half the field angle of 16.3 degrees for all embodiments, and the
  magnification -0.126 of use. Here the object is far away.
- The table was read by an AI from the text of the patent and traced before it was taken.
