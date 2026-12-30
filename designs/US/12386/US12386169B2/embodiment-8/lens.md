# Endoscope objective, 6 elements, 0.5524 mm, f/4

- lens: US12386169B2/embodiment-8
- source: US12386169B2
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5524
- f_number: 4
- half_field_deg: 120
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 6 elements. The focal length is 0.5524 mm at f/4, with a half field of 120
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7, diameter 0.281496.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 120 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.19235 | 1.182976 | 1.5168 / 64.17 | N-BK7, element 1, element 1 |
| 2 | 1.337 | 0.633347 | air |  |
| 3 | 3.182967 | 0.2 | 2.02204 / 29.06 | LASF35, element 2, element 2 |
| 4 | 0.8152746 | 0.3666209 | air |  |
| 5 | 2.237081 | 1.224584 | 1.92286 / 20.88 | N-SF66, element 3, element 3 |
| 6 | -7.384379 | 0.02 | air |  |
| 7 | -7.384379 | 0.03342331 | air |  |
| 8 | -8.916423 | 0.6581249 | 1.804 / 46.53 | S-LAH65VS, element 4, element 4 |
| 9 | -0.9127536 | 0.01998613 | air |  |
| 10 | 3.656165 | 0.9232674 | 1.883 / 40.76 | N-LASF31A, element 5, element 5 |
| 11 | -0.7223008 | 0.3520501 | 1.95906 / 17.47 | S-NPH3, element 6, element 6 |
| 12 | -29.90218 | 0.22 | air |  |
| 13 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 14 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5524 | mm | 0.001 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.281496 mm.
- The lens sees 240 degrees in all, so it also looks backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
