# Endoscope objective, 10 elements, 1.8684 to 2.5976 mm, f/10.1699 to 10.1656

- lens: US6295155B1/embodiment-3
- source: US6295155B1
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, XY polynomial
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.8684 to 2.5976
- f_number: 10.1699 to 10.1656
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus with a movable lens and one cubic phase plate at the stop, from
the patent on frequency converting devices. The plate blurs the picture by the same amount over a
long range of distances, and a computer makes it sharp again. The table gives two positions of the
movable lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY terms: the sag is z = sum of C x^i y^j, with x and y in mm from the axis.

## System

- Object at a distance of 5.75 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.078.
- Image plane: the back of the last glass plate.

| position | focal length | object distance | F-number | d6 | d11 | d25 |
|---|---|---|---|---|---|---|
| 1 | 2.5976 | 5.75 | 10.1699 | 0.48 | 1.34 | 0.006050816 |
| 2 | 1.8684 | 1.92 | 10.1656 | 1.32 | 0.5 | -0.0005812116 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.48 | 1.883 / 40.76 | element 1 |
| 2 | 1.799 | 0.77 | air |  |
| 3 | infinity | 0.62 | 1.51633 / 64.14 | plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.37 | 1.51633 / 64.14 | plate |
| 6 | infinity | d6 | air |  |
| 7 | 4.6 | 0.4 | 1.84666 / 23.78 | element 2 |
| 8 | 1.999 | 0.8 | 1.72 / 43.69 | element 3 |
| 9 | infinity | 0.1 | air |  |
| 10 | 5.228 | 0.58 | 1.79952 / 42.22 | element 4 |
| 11 | -5.228 | d11 | air |  |
| 12 | infinity | 0.2 | 1.51633 / 64.14 | stop, phase plate |
| 13 | infinity | 0.2 | air |  |
| 14 | -4.399 | 0.4 | 1.7552 / 27.51 | element 5 |
| 15 | 4.399 | 0.45 | air |  |
| 16 | 70.676 | 1.06 | 1.788 / 47.37 | element 6 |
| 17 | -4.2 | 0.0998 | air |  |
| 18 | 3.447 | 1.84 | 1.6516 / 58.55 | element 7 |
| 19 | -3.447 | 0.4 | 1.84666 / 23.78 | element 8 |
| 20 | 11.173 | 0.2075 | air |  |
| 21 | 62.315 | 0.36 | 1.883 / 40.76 | element 9 |
| 22 | 8.594 | 1.08 | 1.62374 / 47.05 | element 10 |
| 23 | -8.594 | 0.9 | air |  |
| 24 | infinity | 2.1 | 1.51633 / 64.14 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| term | surface 12 |
|---|---|
| K | 0 |
| x^3 y^0 | -0.52 |
| x^0 y^3 | -0.52 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5976 | mm | 0.0104 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.8684 | mm | 0.00747 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- State (b) follows from the text: the movable lens in front of the stop (surfaces 7 to 11) goes
  0.84 mm towards the image. The printed focal length of 1.8684 mm then comes out, and both objects
  are sharp at the back of the last plate.
- The stop is a square of 0.45 mm along x and y, on the phase plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
