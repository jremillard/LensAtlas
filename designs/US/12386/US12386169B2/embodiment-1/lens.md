# Endoscope objective, 8 elements, 0.54 mm, f/2.8

- lens: US12386169B2/embodiment-1
- source: US12386169B2
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.54
- f_number: 2.8
- half_field_deg: 117.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 8 elements. The focal length is 0.54 mm at f/2.8, with a half field of 117.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 8, diameter 0.508221.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 117.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.55868 | 0.45 | 1.883 / 40.76 | N-LASF31A, element 1, element 1 |
| 2 | 2.025763 | 0.83 | air |  |
| 3 | 3.325 | 0.2 | 1.883 / 40.76 | N-LASF31A, element 2, element 2 |
| 4 | 1.05 | 1.019041 | air |  |
| 5 | -14.08837 | 0.199991 | 1.50847 / 61.19 | N-ZK7, element 3, element 3 |
| 6 | 2.237832 | 2.050761 | 1.9165 / 31.6 | S-LAH88, element 4, element 4 |
| 7 | -12.34576 | 0.01991829 | air |  |
| 8 | infinity | 0.0197823 | air |  |
| 9 | 2.659707 | 1.1507 | 1.72916 / 54.5 | N-LAK34, element 5, element 5 |
| 10 | -1.874717 | 0.01963665 | air |  |
| 11 | 2.117432 | 0.7167899 | 1.755 / 52.32 | S-LAH97, element 6, element 6 |
| 12 | -1.054733 | 0.4242363 | 1.95906 / 17.47 | S-NPH3, element 7, element 7 |
| 13 | -5.81968 | 0.1999944 | 1.92286 / 18.9 | S-NPH2, element 8, element 8 |
| 14 | 8.599747 | 0.196 | air |  |
| 15 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 16 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.54 | mm | 0.001 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.508221 mm.
- The lens sees 235 degrees in all, so it also looks backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
