# Zoom lens, 13 elements, 9.1259 to 71.9821 mm, f/2

- lens: US5870231A/embodiment-2
- source: US5870231A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1259 to 71.9821
- f_number: 2
- half_field_deg: 24.92 to 3.125
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 9.1259 to 71.9821 mm at f/2, with a half field of 24.92
to 3.125 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.1259 | 2 | 24.92 | 1.5 | 30.5474 | 9.6562 | 5.529842 |
| 2 | 25.454 | 2 | 8.975 | 19.917 | 12.132 | 6.2532 | 8.92688 |
| 3 | 71.9821 | 2 | 3.125 | 30.5474 | 1.5 | 10.3792 | 4.81209 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.791 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 41.0696 | 7.8005 | 1.57098 / 71.3 | element 2 |
| 3 | -402.1761 | 0.1 | air |  |
| 4 | 35.8895 | 5.3665 | 1.57098 / 71.3 | element 3 |
| 5 | 119.1882 | d5 | air |  |
| 6 | 308.9133 | 1.2 | 1.73234 / 54.68 | element 4 |
| 7 | 11.4798 | 4.9238 | air |  |
| 8 | -18.1393 | 1.2 | 1.51905 / 69.56 | element 5 |
| 9 | 34.2351 | 0.15 | air |  |
| 10 | 23.8419 | 2.5 | 1.84281 / 21 | element 6 |
| 11 | 103.2619 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 431.8399 | 12.5 | 1.67279 / 57.33 | element 7 |
| 14 | -50.3196 | 0.15 | air |  |
| 15 | 18.6805 | 9.8589 | 1.43985 / 94.97 | element 8 |
| 16 | 847.0418 | 3.1334 | air |  |
| 17 | -25.0553 | 1.5 | 1.85504 / 23.78 | element 9 |
| 18 | -41.4964 | d18 | air |  |
| 19 | 48.2049 | 1.5 | 1.81675 / 22.62 | element 10 |
| 20 | 19.1868 | 1.7705 | air |  |
| 21 | 61.5311 | 2.5 | 1.67279 / 57.33 | element 11 |
| 22 | -49.596 | 0.15 | air |  |
| 23 | 17.4781 | 12.5 | 1.69979 / 55.52 | element 12 |
| 24 | 221.9526 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1259 | mm | 0.0365 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25.454 | mm | 0.102 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 71.9821 | mm | 0.288 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- r4 is printed as 33.8895 and was read as 35.8895: only then do all three focal lengths follow (to
  0.05 %) and the image stays in place.
- The indices are those of known glasses at the e line (546.1 nm), so the table is for this line,
  although the patent does not say so.
- The table was read by an AI from the text of the patent and traced before it was taken.
