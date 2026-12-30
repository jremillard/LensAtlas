# Endoscope objective, 8 elements, 0.535 mm, f/4

- lens: US12386169B2/embodiment-2
- source: US12386169B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.535
- f_number: 4
- half_field_deg: 115
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 8 elements. The focal length is 0.535 mm at f/4, with a half field of 115
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 10, diameter 0.453333.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1 | 0.45 | 1.883 / 40.76 | N-LASF31A, element 1, element 1 |
| 2 | 1.78 | 0.65 | air |  |
| 3 | 3.164661 | 0.2 | 1.883 / 40.76 | N-LASF31A, element 2, element 2 |
| 4 | 0.985 | 0.78 | air |  |
| 5 | -3.73 | 0.23 | 1.56883 / 55.98 | N-BAK4, element 3, element 3 |
| 6 | 3.690252 | 0.67 | 2.0033 / 28.3 | S-LAH79, element 4, element 4 |
| 7 | -20.7 | 0.02008416 | air |  |
| 8 | 1.685 | 0.79 | 1.816 / 46.6 | S-LAH59, element 5, element 5 |
| 9 | infinity | 0.01991532 | air |  |
| 10 | infinity | 0.1198657 | air |  |
| 11 | -7.76 | 0.6196602 | 1.72916 / 54.09 | S-LAL19, element 6, element 6 |
| 12 | -1.26 | 0.01985869 | air |  |
| 13 | 2.175186 | 0.7 | 1.816 / 46.6 | S-LAH59, element 7, element 7 |
| 14 | -0.91 | 0.48 | 1.95906 / 17.47 | S-NPH3, element 8, element 8 |
| 15 | 13.1 | 0.165 | air |  |
| 16 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 17 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.535 | mm | 0.001 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.453333 mm.
- The lens sees 230 degrees in all, so it also looks backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
