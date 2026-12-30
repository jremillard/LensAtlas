# Copying lens, 8 elements, 99.99 to 100.07 mm, f/5.6

- lens: US4319810A/embodiment-2
- source: US4319810A
- example: Second Embodiment in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 99.99 to 100.07
- f_number: 5.6
- wavelength_um: 0.5461
- reading: AI

## Description

A four-group copying lens by Nippon Kogaku, nearly symmetric about the diaphragm. The spaces before
the second and behind the third group change with the magnification, which keeps the coma small. The
focal length is 100 mm at f/5.6.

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
| 1 | 99.99 | -0.1 | 1078.1916 | 1.239 | 1.762 | 88.49945 |
| 2 | 100.01 | -0.2 | 578.14048 | 1.429 | 1.572 | 98.74275 |
| 3 | 100.07 | -0.5 | 277.65147 | 1.953 | 1.048 | 129.4372 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.354 | 8.432 | 1.62541 / 56.9 | element 1 |
| 2 | -192.942 | 2 | 1.52928 / 51.1 | element 2 |
| 3 | 18.122 | d3 | air |  |
| 4 | 28.298 | 1.191 | 1.51871 / 64.2 | element 3 |
| 5 | 12.406 | 3.811 | 1.50038 / 81.9 | element 4 |
| 6 | 42.4 | 6.67 | air |  |
| 7 | -42.4 | 3.811 | 1.50038 / 81.9 | element 5 |
| 8 | -12.406 | 2.477 | 1.51871 / 64.2 | element 6 |
| 9 | -26.607 | d9 | air |  |
| 10 | -18.122 | 2 | 1.52928 / 51.1 | element 7 |
| 11 | 192.942 | 8.623 | 1.62541 / 56.9 | element 8 |
| 12 | -25.363 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_design | focal length | position 2 | 100 | mm | 0.4 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the indices at the g line (435.8 nm) and the C line (656.3 nm), lens by
  lens: 1.63644 and 1.61949; 1.5397 and 1.5237; 1.52667 and 1.51431; 1.50645 and 1.49705; 1.50645
  and 1.49705; 1.52667 and 1.51431; 1.5397 and 1.5237; 1.63644 and 1.61949.
- The focal lengths of the positions are calculated; the patent prints 100 for the lens.
- The object distances are calculated from the printed magnifications.
- The table was read by an AI from the text of the patent and traced before it was taken.
