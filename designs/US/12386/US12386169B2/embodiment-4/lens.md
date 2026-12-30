# Endoscope objective, 6 elements, 0.528 mm, f/4

- lens: US12386169B2/embodiment-4
- source: US12386169B2
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.528
- f_number: 4
- half_field_deg: 115
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 6 elements. The focal length is 0.528 mm at f/4, with a half field of 115
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7, diameter 0.334787.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4 | 0.59 | 1.883 / 40.76 | N-LASF31A, element 1, element 1 |
| 2 | 1.55 | 0.705 | air |  |
| 3 | 4 | 0.1998624 | 1.95375 / 32.32 | S-LAH98, element 2, element 2 |
| 4 | 0.944 | 0.495 | air |  |
| 5 | 4 | 1.95 | 2.0033 / 28.3 | S-LAH79, element 3, element 3 |
| 6 | -4 | 0.02 | air |  |
| 7 | infinity | 0.02 | air |  |
| 8 | infinity | 1.065 | 1.755 / 52.3 | N-LAK336, element 4, element 4 |
| 9 | -1.122 | 0.02 | air |  |
| 10 | 2.925 | 0.745 | 1.816 / 46.6 | S-LAH59, element 5, element 5 |
| 11 | -0.8 | 0.27 | 1.92286 / 18.9 | S-NPH2, element 6, element 6 |
| 12 | 6.0525 | 0.3938605 | air |  |
| 13 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 14 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.528 | mm | 0.001 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.334787 mm.
- The lens sees 230 degrees in all, so it also looks backward.
- The glass of surface 8 is printed N-LAK336. It is read as N-LAK33B, which stands in table 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
