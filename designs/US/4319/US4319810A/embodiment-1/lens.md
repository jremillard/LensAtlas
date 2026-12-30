# Copying lens, 8 elements, 99.765 to 100.09 mm, f/4.5

- lens: US4319810A/embodiment-1
- source: US4319810A
- example: First Embodiment in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 99.765 to 100.09
- f_number: 4.5
- wavelength_um: 0.5461
- reading: AI

## Description

A four-group copying lens by Nippon Kogaku, nearly symmetric about the diaphragm. The spaces before
the second and behind the third group change with the magnification, which keeps the coma small. The
focal length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.

## System

- The object distance from surface 1 changes: see the table.
- Stop: between surfaces 6 and 7, in the middle of the space. The text puts the diaphragm between
  the second and the third group.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d3 | d9 | d12 |
|---|---|---|---|---|---|---|
| 1 | 99.765 | 0 | infinity | 1.071 | 2.428 | 67.72765 |
| 2 | 99.781 | -0.033333 | 3065.55035 | 1.143 | 2.356 | 71.17224 |
| 3 | 99.828 | -0.1 | 1070.12457 | 1.357 | 2.142 | 78.18136 |
| 4 | 99.985 | -0.5 | 270.90124 | 2.071 | 1.428 | 119.3665 |
| 5 | 100.09 | -1 | 170.38544 | 2.571 | 0.928 | 170.2922 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.704 | 11.424 | 1.62285 / 60.4 | element 1 |
| 2 | -1213.8 | 3.57 | 1.52928 / 51.1 | element 2 |
| 3 | 18.307 | d3 | air |  |
| 4 | 26.775 | 1.142 | 1.51871 / 64.2 | element 3 |
| 5 | 12.709 | 4.284 | 1.50178 / 81.9 | element 4 |
| 6 | 45.196 | 6 | air |  |
| 7 | -50.123 | 5.14 | 1.50178 / 81.9 | element 5 |
| 8 | -11.567 | 2.142 | 1.51871 / 64.2 | element 6 |
| 9 | -27.018 | d9 | air |  |
| 10 | -18.493 | 4.57 | 1.52928 / 51.1 | element 7 |
| 11 | 249.9 | 12.281 | 1.62541 / 56.9 | element 8 |
| 12 | -28.787 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_design | focal length | position 3 | 100 | mm | 0.4 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the indices at the g line (435.8 nm) and the C line (656.3 nm), lens by
  lens: 1.6331 and 1.61727; 1.5397 and 1.5237; 1.52667 and 1.51431; 1.50785 and 1.49845; 1.50785 and
  1.49845; 1.52667 and 1.51431; 1.5397 and 1.5237; 1.63644 and 1.61949.
- The focal lengths of the positions are calculated; the patent prints 100 for the lens.
- The object distances are calculated from the printed magnifications.
- The heading of the first column of the spaces is lost in the text. It is read as an object at
  infinity, because the spaces of the four other columns follow the magnifications 1/30, 1/10, 1/2
  and 1/1.
- The table was read by an AI from the text of the patent and traced before it was taken.
