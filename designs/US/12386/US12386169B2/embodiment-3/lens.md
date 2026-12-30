# Endoscope objective, 6 elements, 0.526 mm, f/4

- lens: US12386169B2/embodiment-3
- source: US12386169B2
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.526
- f_number: 4
- half_field_deg: 115
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 6 elements. The focal length is 0.526 mm at f/4, with a half field of 115
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7, diameter 0.364779.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4 | 0.79 | 1.883 / 40.76 | N-LASF31A, element 1, element 1 |
| 2 | 1.55 | 0.8 | air |  |
| 3 | 4 | 0.2 | 1.9165 / 31.6 | S-LAH88, element 2, element 2 |
| 4 | 0.8 | 0.48 | air |  |
| 5 | 4 | 1.78 | 1.83481 / 42.7 | S-LAH55, element 3, element 3 |
| 6 | -2 | 0.02 | air |  |
| 7 | infinity | 0.01975939 | air |  |
| 8 | 10.75 | 0.99 | 1.6516 / 58.55 | S-LAL7, element 4, element 4 |
| 9 | -1.2 | 0.125 | air |  |
| 10 | 3.5 | 0.6450499 | 1.816 / 46.6 | S-LAH59, element 5, element 5 |
| 11 | -0.8 | 0.1998505 | 1.95906 / 17.47 | S-NPH3, element 6, element 6 |
| 12 | 16.42 | 0.396 | air |  |
| 13 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 14 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.526 | mm | 0.001 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.364779 mm.
- The lens sees 230 degrees in all, so it also looks backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
