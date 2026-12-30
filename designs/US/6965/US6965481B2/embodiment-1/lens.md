# Zoom lens, 22 elements, 9.5 to 185.25 mm, f/1.85 to 2.85

- lens: US6965481B2/embodiment-1
- source: US6965481B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 185.25
- f_number: 1.85 to 2.85
- half_field_deg: 30.05 to 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing system". It has
22 elements with spherical surfaces only. The focal length is 9.5 to 185.25 mm at f/1.85 to 2.85,
with a half field of 30.05 to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.85 | 30.05 | 0.65 | 53.75 | 5.1 | 10.00665 |
| 2 | 38 | not given | not given | 35.6 | 13.79 | 10.11 | 10.00856 |
| 3 | 185.25 | 2.85 | 1.7 | 52.03 | 6.32 | 1.15 | 10.04654 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 600.261 | 2.2 | 1.76168 / 27.5 | element 1 |
| 2 | 81.461 | 11.42 | 1.49845 / 81.6 | element 2 |
| 3 | -290.956 | 7.63 | air |  |
| 4 | 86.701 | 7.86 | 1.62267 / 60.3 | element 3 |
| 5 | 3044.71 | 0.15 | air |  |
| 6 | 66.016 | 6.01 | 1.73234 / 54.7 | element 4 |
| 7 | 145.708 | d7 | air |  |
| 8 | 111.445 | 0.8 | 1.88814 / 40.8 | element 5 |
| 9 | 16.812 | 4.65 | air |  |
| 10 | -47.842 | 0.7 | 1.82017 / 46.6 | element 6 |
| 11 | 33.779 | 2.24 | air |  |
| 12 | 28.944 | 5.2 | 1.81264 / 25.4 | element 7 |
| 13 | -29.192 | 0.54 | air |  |
| 14 | -24.664 | 0.7 | 1.79196 / 47.4 | element 8 |
| 15 | 132.572 | d15 | air |  |
| 16 | -28.806 | 0.75 | 1.74679 / 49.3 | element 9 |
| 17 | 37.218 | 3.81 | 1.85501 / 23.9 | element 10 |
| 18 | 449.023 | d18 | air |  |
| 19 | infinity | 1.8 | air | stop |
| 20 | -231.233 | 3.33 | 1.6734 / 47.2 | element 11 |
| 21 | -49.133 | 0.2 | air |  |
| 22 | -170.365 | 4.05 | 1.51976 / 52.4 | element 12 |
| 23 | -38.625 | 0.2 | air |  |
| 24 | 36.315 | 10.16 | 1.48915 / 70.2 | element 13 |
| 25 | -35.564 | 1.66 | 1.83932 / 37.2 | element 14 |
| 26 | infinity | 36 | air |  |
| 27 | 97.385 | 6.35 | 1.50349 / 56.4 | element 15 |
| 28 | -44.438 | 0.2 | air |  |
| 29 | -535.654 | 1.4 | 1.83932 / 37.2 | element 16 |
| 30 | 21.016 | 7.22 | 1.50349 / 56.4 | element 17 |
| 31 | -424.093 | 1.5 | air |  |
| 32 | 38.505 | 8.29 | 1.52033 / 58.9 | element 18 |
| 33 | -27.482 | 1.4 | 1.77621 / 49.6 | element 19 |
| 34 | 91.36 | 0.3 | air |  |
| 35 | 38.429 | 6.84 | 1.5343 / 48.8 | element 20 |
| 36 | -52.407 | 5 | air |  |
| 37 | infinity | 30 | 1.60718 / 38 | element 21 |
| 38 | infinity | 16.2 | 1.51825 / 64.2 | element 22 |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.038 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 185.25 | mm | 0.741 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- r32 is printed as 36.505 and was read as 38.505: only then do all three focal lengths follow, and
  the image is sharp.
- Index: the indices are those of known glasses at the e line (546.1 nm), for example 1.76168 / 27.5
  is the glass with 1.75520 at the d line, although the patent speaks of the d line. The file keeps
  the d line, as the patent says.
- The patent also prints a range extender that is put into the longest air space behind the stop and
  doubles the focal length. It is not in this file.
- The table was read by an AI from the text of the patent and traced before it was taken.
