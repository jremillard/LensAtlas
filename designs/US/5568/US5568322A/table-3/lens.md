# Camera lens, 3 elements, 39.69 mm, f/4.5

- lens: US5568322A/table-3
- source: US5568322A
- example: Table 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.69
- f_number: 4.5
- half_field_deg: 29
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 3 elements with spherical surfaces only. The focal length is 39.69 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.766 | 3.13 | 1.72794 / 38 | element 1 |
| 2 | 16.404 | 0.97 | air |  |
| 3 | -26.064 | 0.5 | 1.72311 / 29.5 | element 2 |
| 4 | 13.247 | 0.7 | air |  |
| 5 | 24.673 | 3.74 | 1.80811 / 46.6 | element 3 |
| 6 | -19.368 | 1 | air |  |
| 7 | infinity | 34.834016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.69 | mm | 0.159 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 34.83 | mm | 0.139 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The rear edge of the lens barrel is the stop, 1 mm behind the last lens. The printed flange back
  of 34.83 mm counts from there.
