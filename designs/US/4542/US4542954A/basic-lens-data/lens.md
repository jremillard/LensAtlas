# Wide-angle long-wave infrared lens of salt crystals, 24 inches, f/3, 60 degrees

- lens: US4542954A/basic-lens-data
- source: US4542954A
- example: Basic lens data, in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 3
- wavelength_um: 10.0
- reading: AI

## Description

A lens for the middle and far infrared, where glass and even germanium stop to work well. All six
lenses are pressed from salts: potassium bromide, cesium iodide and potassium iodide. It covers 60
degrees and forms its image on a curved surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices are from the literature for 10 um:
  potassium bromide 1.52502, cesium iodide 1.73916, potassium iodide 1.62023.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 445.64518 | 72.1791 | 1.52502 | potassium bromide |
| 2 | 338.13242 | 32.81599 | air |  |
| 3 | 415.50653 | 60.8442 | 1.73916 | cesium iodide |
| 4 | 667.41835 | 24.26086 | air |  |
| 5 | 1977.45894 | 74.11397 | 1.73916 | cesium iodide |
| 6 | -3742.13143 | 23.9646 | air |  |
| 7 | infinity | 165.58875 | air | stop |
| 8 | 1973.85193 | 44.47095 | 1.73916 | cesium iodide |
| 9 | -3063.17396 | 26.46761 | air |  |
| 10 | -3477.69663 | 63.19116 | 1.73916 | cesium iodide |
| 11 | -547.08448 | 3.39242 | air |  |
| 12 | -677.2195 | 62.59741 | 1.62023 | potassium iodide |
| 13 | -1741.52293 | 316.01126 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 609.6 | mm | 2.4 | printed | text, "EFL is equal to 24 inches" |
| bf | image distance |  | 316.011 | mm | 0.6 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives inches. All lengths were multiplied by 25.4.
- The image surface is curved: its radius is -36.61062 inches (-929.9 mm).
- The patent names no main wavelength. At 10 um the focal length is 24.00 inches and the image lies
  0.003 inches from the printed place; at 15 um they are 24.15 and 0.145 inches farther.
- The table was read by an AI from the text of the patent and traced before it was taken.
