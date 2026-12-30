# Zoom lens, 9 elements, 25.5 to 48.8 mm, f/4.06 to 5.61

- lens: US5715097A/embodiment-3
- source: US5715097A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 48.8
- f_number: 4.06 to 5.61
- half_field_deg: 41.23 to 23.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 25.5 to 48.8 mm at f/4.06 to 5.61, with a half field of 41.23 to 23.81
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by κ = 1 + K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d18 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 4.06 | 41.23 | 24.10513 | 3.25788 | 45.02332 |
| 2 | 35 | 4.69 | 31.81 | 10.84621 | 3.25788 | 54.4132 |
| 3 | 48.8 | 5.61 | 23.81 | 0.78189 | 3.25788 | 68.05323 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.7006 | 2.6507 | 1.6935 / 53.8 | element 1 |
| 2 | 15.5924 | 5.85 | air | asphere |
| 3 | 38.6054 | 2.3412 | 1.79631 / 40.9 | element 2 |
| 4 | 22.9736 | 4.4493 | air |  |
| 5 | 24.0781 | 4.0233 | 1.73037 / 25.5 | element 3 |
| 6 | 51.4787 | d6 | air |  |
| 7 | 122.0187 | 1 | 1.78797 / 47.5 | element 4 |
| 8 | 42.4317 | 1.7 | 1.59318 / 67.9 | element 5 |
| 9 | -43.6905 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 20.5921 | 5.5 | 1.54813 / 45.9 | element 6 |
| 12 | -57.9038 | 1.2 | air |  |
| 13 | -26.3136 | 7.2 | 1.75692 / 31.6 | element 7 |
| 14 | 26.88 | 1.75 | air |  |
| 15 | -89.8671 | 2.7159 | 1.59318 / 67.9 | element 8 |
| 16 | -18.0462 | 0.7 | air |  |
| 17 | -49.3392 | 2.0333 | 1.49782 / 82.52 | element 9 |
| 18 | -29.2451 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4557 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 45.02332 | mm | 0.153 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.4132 | mm | 0.21 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.05323 | mm | 0.2928 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
