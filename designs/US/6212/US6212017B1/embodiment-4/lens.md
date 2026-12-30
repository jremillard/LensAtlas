# Zoom lens, 12 elements, 34.5 to 70 mm, f/4.3 to 5.6

- lens: US6212017B1/embodiment-4
- source: US6212017B1
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.5 to 70
- f_number: 4.3 to 5.6
- half_field_deg: 33.2 to 17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Soft focus lens systems". It has
12 elements with spherical surfaces only. The focal length is 34.5 to 70 mm at f/4.3 to 5.6, with a
half field of 33.2 to 17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 |
|---|---|---|---|---|---|---|
| 1 | 34.5 | 4.3 | 33.2 | 4.39 | 12.65 | 38.5 |
| 2 | 49.96 | 4.8 | 23.4 | 16.64 | 7.14 | 44.09 |
| 3 | 70 | 5.6 | 17 | 23.59 | 2.09 | 52.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.901 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 89.378 | 5.89 | 1.65844 / 50.9 | element 2 |
| 3 | -464.394 | 0.1 | air |  |
| 4 | 38.347 | 5 | 1.6968 / 55.5 | element 3 |
| 5 | 54.807 | d5 | air |  |
| 6 | 69.474 | 1.1 | 1.8044 / 39.6 | element 4 |
| 7 | 15.035 | 7.85 | air |  |
| 8 | 1001.82 | 5.26 | 1.74077 / 27.8 | element 5 |
| 9 | -14.511 | 1.2 | 1.783 / 36.1 | element 6 |
| 10 | 44.447 | 0.1 | air |  |
| 11 | 24.082 | 2.6 | 1.84666 / 23.8 | element 7 |
| 12 | 46.226 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 17.708 | 5 | 1.48749 / 70.2 | element 8 |
| 15 | -17.064 | 0.36 | air |  |
| 16 | -15.159 | 1.1 | 1.62004 / 36.3 | element 9 |
| 17 | -130.787 | 6.12 | air |  |
| 18 | -188.532 | 2.67 | 1.618 / 63.4 | element 10 |
| 19 | -20.102 | 0.15 | air |  |
| 20 | 107.024 | 4.14 | 1.7725 / 49.6 | element 11 |
| 21 | -44.701 | 3.45 | air |  |
| 22 | -14.926 | 1 | 1.70035 / 37.9 | element 12 |
| 23 | -723.881 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.5 | mm | 0.138 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.5 | mm | 0.207 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 49.96 | mm | 0.2 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 44.09 | mm | 0.29976 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.05 | mm | 0.42 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A soft focus lens: it has strong spherical aberration on purpose. The patent prints it as SAU =
  -5.35 mm at the short end, and the table gives -5.3 mm at the edge of the aperture.
- The table prints the diaphragm without a surface number. Here it is surface 13, so the numbers
  behind it are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
