# Scanner lens, 4 elements, 21.9 mm, f/6

- lens: US7599130B2/example-2
- source: US7599130B2
- example: Example 2, in text.md
- type: scanner lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.9
- f_number: 6
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Fujinon from the patent "Image reading lens and image reading apparatus", for reading
documents in scanners and copiers. It has 4 elements. The original lies on a glass plate and is
reduced 8.06 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.8 | 1.51680 / 64.2 | original cover glass |
| 2 | infinity | 197.02 | air |  |
| 3 | -16.37 | 2.5 | 1.80518 / 25.4 | element 1 |
| 4 | -53.97 | 0.21 | air |  |
| 5 | 7.9 | 3.04 | 1.75500 / 52.3 | element 2 |
| 6 | -34.08 | 0 | air |  |
| 7 | infinity | 1.4 | air | stop |
| 8 | -8.78 | 3.86 | 1.62004 / 36.3 | element 3 |
| 9 | -8.21 | 2.33 | air |  |
| 10 | -4.38 | 1.92 | 1.72825 / 28.5 | element 4 |
| 11 | -8.43 | 14.23 | air |  |
| 12 | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 13 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.9 | mm | 0.0876 | printed | lens table of Example 2 in text.md |
| m | magnification | original on the glass plate | -0.124 |  | 0.000496 | printed | lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
