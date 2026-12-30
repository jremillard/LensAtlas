# Zoom lens of a hybrid camera with a beam splitter for its viewfinder, f = 3.4 to 7.4 mm, f/2.4

- lens: US6556791B1/table-1
- source: US6556791B1
- example: Example I, Tables I to III, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 3.38 to 7.4
- f_number: 2.4
- half_field_deg: 12.31 to 27.68
- wavelength_um: 0.546
- reading: AI

## Description

A small zoom lens by Kodak for a camera that takes a film picture and an electronic one at once.
This lens makes the electronic picture. A half-silvered plate behind its stop sends part of the
light to the optical viewfinder, so both see the same field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm (e line), the wavelength the patent calculates with, and the Abbe
  number is the printed one of the d line. The patent prints only the glass names and the numbers of
  the d line; the e-line indexes are from the Ohara and Schott catalogs, for the plastics calculated
  (Zeonex 480R is printed).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | B | C |
|---|---|---|---|---|
| 1 | 3.38 | 27.68 | 14.284 | 0.3 |
| 2 | 3.996 | 23.21 | 11.65 | 1.264 |
| 3 | 4.461 | 20.7 | 10.218 | 2.043 |
| 4 | 5.438 | 16.86 | 8.01 | 3.684 |
| 5 | 6.354 | 14.37 | 6.563 | 5.229 |
| 6 | 7.4 | 12.31 | 5.385 | 7.002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4791 | 0.75 | 1.88815 / 40.8 (S-LAH58) |  |
| 2 | 6.6466 | B | air |  |
| 3 | 13.2967 | 1.833 | 1.83945 / 42.7 (S-LAH55) |  |
| 4 | -19.1063 | C | air |  |
| 5 | infinity | 3.24 | air | diaphragm, stop |
| 6 | infinity | 0.5 | 1.51872 / 64.2 (BK7) | beam splitter plate, tilted by 45 degrees in the camera |
| 7 | infinity | 3.637 | air |  |
| 8 | infinity | 0.075 | 1.6655 / 30.0 (polyester) | blocking filter |
| 9 | infinity | 0.7029 | air |  |
| 10 | 5.777 | 2.5168 | 1.88815 / 40.8 (S-LAH58) |  |
| 11 | -6.71 | 0.3 | air |  |
| 12 | -4.789 | 0.81 | 1.85504 / 23.8 (S-TIH53) |  |
| 13 | -46.715 | 0.446 | air |  |
| 14 | infinity | 0.5 | 1.51354 / 51.0 (FTL8) | cover glass of the sensor |
| 15 | infinity | 0.425 | 1.53123 / 51.7 (SSL2) | cement of the sensor |
| 16 | infinity | 0.03 | air |  |

Materials are index at 546.1 nm / Abbe number of the d line. Printed glass names are kept.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.38 | mm | 0.0135 | printed | Tables II and III |
| f_2 | focal length | position 2 | 3.996 | mm | 0.016 | printed | Tables II and III |
| f_3 | focal length | position 3 | 4.461 | mm | 0.0178 | printed | Tables II and III |
| f_4 | focal length | position 4 | 5.438 | mm | 0.0218 | printed | Tables II and III |
| f_5 | focal length | position 5 | 6.354 | mm | 0.0254 | printed | Tables II and III |
| f_6 | focal length | position 6 | 7.4 | mm | 0.0296 | printed | Tables II and III |
| front_1_to_2 | focal length of surfaces 1 to 2 |  | -11.37 | mm | 0.0455 | printed | below Table IV |
| front_3_to_4 | focal length of surfaces 3 to 4 |  | 9.59 | mm | 0.0384 | printed | below Table IV |
| lens_3 | focal length of the S-LAH58 lens |  | 3.86 | mm | 0.0154 | printed | below Table IV |
| lens_4 | focal length of the S-TIH53 lens |  | -6.3 | mm | 0.0252 | printed | below Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is the horizontal one. The sensor picture is 3.313 mm wide.
- Surfaces 6 and 7 are the beam splitter plate, which stands at 45 degrees in the camera. Here it is
  listed as a plate across the axis.
- The patent does not list the distances around the plate. The text puts the filter 6.84 mm behind
  the stop, but the printed total length (30.35 mm) needs 7.38 mm. With this the focal lengths and
  the back focus fit at all six positions to 0.05 %, so it is used.
- The radius of the second face of the S-TIH53 lens is printed as 46.715 without a minus sign. The
  printed focal length of this lens, -6.30 mm, needs -46.715.
- The last distance is the printed back focus of position 1. It changes from 0.03 to 0.07 mm over
  the zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
