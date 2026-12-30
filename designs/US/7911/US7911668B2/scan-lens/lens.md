# F-theta scan lens for ultrashort pulses, 300 mm

- lens: US7911668B2/scan-lens
- source: US7911668B2
- example: Table 1, scan lens in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 10.3
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

F-theta scan lens for ultrashort laser pulses at 800 nm, five single lenses. By Palo Alto Research
Center Incorporated, from the patent "Ultra-short pulse scanning optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 50 in front of surface 1.
- F-number 10.3 (focal length divided by entrance pupil diameter).
- Half field: 14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.601309 | 10 | 1.61272 / 58.6 | element 1 |
| 2 | -50.61471 | 2 | air |  |
| 3 | -49.266774 | 12.5 | 1.498311 / 65.1 | element 2 |
| 4 | -77.750334 | 2.176 | air |  |
| 5 | -796.392712 | 15 | 1.7725 / 49.6 | element 3 |
| 6 | -108.095897 | 24.601 | air |  |
| 7 | -109.124514 | 15 | 1.78472 / 25.7 | element 4 |
| 8 | 333.498593 | 3 | air |  |
| 9 | 379.265401 | 17.5 | 1.880669 / 41 | element 5 |
| 10 | -186.497305 | 320.211 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 300 | mm | 1.5 | printed | Table 1, scan lens in text.md |
| image | distance of the image from the last surface | object at infinity | 320.211 | mm | 1.5 | printed | Table 1, scan lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses the lens at 800 nm and prints the index at the d line. With the d line the focal
  length is 300.9 mm and the focus 321.4 mm; with the glasses at 800 nm about 298.7 and 318.9 mm.
- The stop is the facet of the polygon mirror. The laser beam of 2.5 mm (1/e2) is 29.2 mm wide
  behind the beam expander, so the lens works at about f/10.
- The F-number is calculated from the printed beam: 2.5 mm times 11.67 is 29.2 mm, for a focal
  length of 300 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
