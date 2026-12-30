# Zoom projection lens, 14 elements, focal length 1 to 1.3, f/1.63 to 2.12

- lens: US7558002B2/example-1
- source: US7558002B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.3
- f_number: 1.63 to 2.12
- half_field_deg: 27.5 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.3 at f/1.63 to 2.12,
with a half field of 27.5 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 27.5 | 1.062 | 0.095 | 0.902 | 0.031 | 0.015 | -0.00113222 |
| 2 | 1.3 | 2.12 | 21.7 | 0.641 | 0.299 | 0.425 | 0.421 | 0.319 | -0.001275056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.405 | 0.245 | 1.7725 / 49.6 | element 1 |
| 2 | 63.893 | 0.01 | air |  |
| 3 | 2.965 | 0.069 | 1.6968 / 55.5 | element 2 |
| 4 | 1.123 | 0.401 | air |  |
| 5 | -3.025 | 0.054 | 1.618 / 63.4 | element 3 |
| 6 | 1.864 | d6 | air |  |
| 7 | -26.423 | 0.058 | 1.84666 / 23.8 | element 4 |
| 8 | 1.545 | 0.315 | 1.64769 / 33.8 | element 5 |
| 9 | -3.658 | 0.007 | air |  |
| 10 | 2.144 | 0.264 | 1.804 / 46.6 | element 6 |
| 11 | -5.42 | d11 | air |  |
| 12 | 1.158 | 0.073 | 1.62041 / 60.3 | element 7 |
| 13 | 0.827 | 0.22 | 1.834 / 37.2 | element 8 |
| 14 | 0.892 | d14 | air |  |
| 15 | 4.077 | 0.102 | 1.72916 / 54.7 | element 9 |
| 16 | -6.952 | d16 | air |  |
| 17 | 1.959 | 0.037 | 1.51742 / 52.4 | element 10 |
| 18 | 1.064 | 0.208 | air |  |
| 19 | -0.744 | 0.046 | 1.7552 / 27.5 | element 11 |
| 20 | 2.547 | 0.289 | 1.43875 / 95 | element 12 |
| 21 | -1.031 | 0.01 | air |  |
| 22 | 7.815 | 0.297 | 1.618 / 63.4 | element 13 |
| 23 | -1.312 | d23 | air |  |
| 24 | 2.043 | 0.254 | 1.83481 / 42.7 | element 14 |
| 25 | infinity | 0.434 | air |  |
| 26 | infinity | 1.058 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1.3 | mm | 0.0052 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
