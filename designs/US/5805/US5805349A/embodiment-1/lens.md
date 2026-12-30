# Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.9

- lens: US5805349A/embodiment-1
- source: US5805349A
- example: First Embodiment in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1 to 1.0243
- f_number: 2.9
- half_field_deg: 52.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus type lens". It has 12 elements and 1
aspheric surface. The focal length is 1 to 1.0243 mm at f/2.9, with a half field of 52.6 degrees.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d14 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 2.9 | 52.6 | 0.7734 | 0.21478 | 2.32808 |
| 2 | 1.0024 | 39.0239 | not given | not given | 0.757 | 0.2033 | 2.356262 |
| 3 | 1.0082 | 10.7332 | not given | not given | 0.71697 | 0.17528 | 2.427175 |
| 4 | 1.0243 | 3.2224 | not given | not given | 0.61171 | 0.1016 | 2.629478 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4449 | 0.1277 | 1.796681 / 45.37 | element 1 |
| 2 | 0.7977 | 0.8262 | air | asphere |
| 3 | -12.8834 | 0.1352 | 1.796681 / 45.37 | element 2 |
| 4 | 2.0286 | 0.1803 | air |  |
| 5 | 8.2106 | 0.1202 | 1.79631 / 40.9 | element 3 |
| 6 | 1.7841 | 0.338 | 1.5168 / 64.1 | element 4 |
| 7 | 14.9093 | 0.03 | air |  |
| 8 | 2.9398 | 0.3755 | 1.804581 / 25.5 | element 5 |
| 9 | -3.3167 | d9 | air |  |
| 10 | -8.1707 | 0.1652 | 1.48749 / 70.41 | element 6 |
| 11 | -1.7803 | 0.0075 | air |  |
| 12 | 1.4924 | 0.338 | 1.48749 / 70.41 | element 7 |
| 13 | -1.2891 | 0.338 | 1.840421 / 43.35 | element 8 |
| 14 | 5.9201 | d14 | air |  |
| 15 | infinity | 0.0751 | air | stop |
| 16 | 5.0476 | 0.3755 | 1.796681 / 45.37 | element 9 |
| 17 | 1.3988 | 0.3004 | 1.51823 / 58.9 | element 10 |
| 18 | -1.4377 | 0.0075 | air |  |
| 19 | 4.5811 | 0.0976 | 1.834 / 37.17 | element 11 |
| 20 | 0.9899 | 0.3004 | 1.48749 / 70.41 | element 12 |
| 21 | -2.4444 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5074 | -1.7896E-02 | -5.5703E-02 | 6.6113E-02 | -5.6751E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.32808 | mm | 0.004 | printed | First Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.089 |  | 0.000534 | printed | First Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 2.35621 | mm | 0.003 | printed | First Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 2.42713 | mm | 0.003 | printed | First Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 2.62943 | mm | 0.003 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are kept here, read as mm.
- Some printed magnifications of near positions (-0.025, -0.2408) differ by up to 11 percent from
  the trace; the image distances agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
