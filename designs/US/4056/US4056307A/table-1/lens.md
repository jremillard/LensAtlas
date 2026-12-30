# Scan lens made only of cylinder lenses, 241 mm

- lens: US4056307A/table-1
- source: US4056307A
- example: Table I, in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 8
- half_field_deg: 27
- wavelength_um: 0.5145
- reading: AI

## Description

Focuses a green laser on a line 9 inches long. Six cylinder lenses focus it along the line, and a
seventh, crossed one close to the image focuses it across the line. The height grows evenly with the
angle. By Perkin-Elmer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 514.5 nm. The Abbe number is that of the d line.
- Toroid and cylinder: the radius cell gives the radius in the y-z plane (scan direction) and in the x-z plane.

## System

- Object at infinity.
- Stop: 102.293 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: -80.4545, x: infinity | 21.4859 | 1.81981 / 25.4 | SF6 |
| 2 | y: -98.392, x: infinity | 3.8379 | air |  |
| 3 | y: 1288.08, x: infinity | 25.4 | 1.81981 / 25.4 | SF6 |
| 4 | y: -449.778, x: infinity | 49.4792 | air |  |
| 5 | y: 654.439, x: infinity | 35.56 | 1.81981 / 25.4 | SF6 |
| 6 | y: -460.24, x: infinity | 1.3081 | air |  |
| 7 | y: 203.36, x: infinity | 17.6657 | 1.81981 / 25.4 | SF6 |
| 8 | y: 168.93, x: infinity | 100.8888 | air |  |
| 9 | y: -161.709, x: infinity | 53.1647 | 1.81981 / 25.4 | SF6 |
| 10 | y: -251, x: infinity | 0.9398 | air |  |
| 11 | y: 849.587, x: infinity | 31.75 | 1.81981 / 25.4 | SF6 |
| 12 | y: -1001.64, x: infinity | 42.4155 | air |  |
| 13 | y: infinity, x: 19.8857 | 25.4 | 1.81981 / 25.4 | SF6 |
| 14 | infinity | 10.2641 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y |  | 241.3 | mm | 1.3 | printed | Table I (9.5 inches) |
| bf | distance from the last surface to the image |  | 10.2641 | mm | 0.4 | printed | Table I (.4041 inches) |
| image_height_13.5 | height of the middle ray at 13.5 degrees | y direction, stop 102.293 in front of surface 1 | 57.129 | mm | 0.15 | printed | Tables 3 to 6 (H) |
| image_height_19.09 | height of the middle ray at 19.09 degrees | y direction, stop 102.293 in front of surface 1 | 80.788 | mm | 0.15 | printed | Tables 3 to 6 (H) |
| image_height_23.38 | height of the middle ray at 23.38 degrees | y direction, stop 102.293 in front of surface 1 | 98.952 | mm | 0.15 | printed | Tables 3 to 6 (H) |
| image_height_27 | height of the middle ray at 27 degrees | y direction, stop 102.293 in front of surface 1 | 114.301 | mm | 0.15 | printed | Tables 3 to 6 (H) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives lengths in inches. They were multiplied by 25.4 here.
- The patent prints the index 1.805 and names the glass SF-6 and the laser, 514.5 nm. The index here
  is that of SF6 at this color, from its catalog formula. With it the image falls in the same plane
  in both directions and the printed heights come out within 0.1 %; with 1.805 the focus lies 5 mm
  behind the image plane.
- The image height is printed for five angles from 0 to 27 degrees.
- The table prints 99999.9999 for the radius of surface 14. That is a flat surface.
- The opening is a square.
- The table was read by an AI from the text of the patent and traced before it was taken.
