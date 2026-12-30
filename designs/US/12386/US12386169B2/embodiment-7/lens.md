# Endoscope objective, 6 elements, 0.5225 mm, f/4

- lens: US12386169B2/embodiment-7
- source: US12386169B2
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5225
- f_number: 4
- half_field_deg: 117.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 6 elements. The focal length is 0.5225 mm at f/4, with a half field of 117.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7, diameter 0.285469.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 117.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.111192 | 1.3 | 1.8 / 29.84 | S-NBH55, element 1, element 1 |
| 2 | 1.337 | 0.7524318 | air |  |
| 3 | 5.351464 | 0.2 | 1.8 / 29.84 | S-NBH55, element 2, element 2 |
| 4 | 0.8152746 | 0.3556025 | air |  |
| 5 | 2.527006 | 1.164849 | 1.92286 / 20.88 | N-SF66, element 3, element 3 |
| 6 | -4.35126 | 0.06336355 | air |  |
| 7 | infinity | 0.01969143 | air |  |
| 8 | -36.85842 | 0.7725588 | 1.755 / 52.32 | S-LAH97, element 4, element 4 |
| 9 | -0.9044592 | 0.01950727 | air |  |
| 10 | 3.323635 | 0.7508668 | 1.788 / 47.4 | S-LAH64, element 5, element 5 |
| 11 | -0.7232511 | 0.2031823 | 1.95906 / 17.47 | S-NPH3, element 6, element 6 |
| 12 | -9.779682 | 0.324 | air |  |
| 13 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 14 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5225 | mm | 0.001 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.285469 mm.
- The lens sees 235 degrees in all, so it also looks backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
