# Endoscope objective, 8 elements, 0.524 mm, f/2.8

- lens: US12386169B2/embodiment-6
- source: US12386169B2
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.524
- f_number: 2.8
- half_field_deg: 117.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Hoya from a patent on objective lenses for endoscopes with more than 220
degrees of view. It has 8 elements. The focal length is 0.524 mm at f/2.8, with a half field of
117.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 11, diameter 0.466845.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 117.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.457952 | 0.465 | 1.883 / 40.76 | N-LASF31A, element 1, element 1 |
| 2 | 1.433196 | 0.8250966 | air |  |
| 3 | 5.172053 | 0.205 | 1.883 / 40.76 | N-LASF31A, element 2, element 2 |
| 4 | 0.851609 | 0.305 | air |  |
| 5 | 1.352223 | 0.264521 | 1.7645 / 49.09 | L-LAH91, element 3, element 3 |
| 6 | 0.7774331 | 0.16 | air |  |
| 7 | 1.420964 | 0.5499949 | 1.90525 / 35.04 | S-LAH93, element 4, element 4 |
| 8 | -2.37154 | 0.025 | air |  |
| 9 | -1.973259 | 0.4522523 | 1.6516 / 58.52 | N-LAK7, element 5, element 5 |
| 10 | -1.241067 | 0.03150913 | air |  |
| 11 | infinity | 0.2157904 | air |  |
| 12 | -4.307316 | 0.3943424 | 1.804 / 46.6 | S-LAH65V, element 6, element 6 |
| 13 | -1.300063 | 0.02 | air |  |
| 14 | 3.031296 | 0.7344458 | 1.755 / 52.3 | N-LAK336, element 7, element 7 |
| 15 | -0.7485767 | 0.4092024 | 1.95906 / 17.47 | S-NPH3, element 8, element 8 |
| 16 | -6.679741 | 0.223 | air |  |
| 17 | infinity | 0.4 | 1.50847 / 61.19 | cover glass |
| 18 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.524 | mm | 0.001 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The clear diameter of the stop is printed: 0.466845 mm.
- The lens sees 235 degrees in all, so it also looks backward.
- The glass of surface 14 is printed N-LAK336. It is read as N-LAK33B, which stands in table 10.
- **Misprint:** the radius of surface 15 is printed 0.7485767 without a minus sign. With it the
  focal length is 0.380 mm; with -0.7485767 it is 0.5237 mm (printed 0.524) and all rays meet
  sharply.
- The table was read by an AI from the text of the patent and traced before it was taken.
