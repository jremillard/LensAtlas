# Telephoto lens, 6 elements, 9.545 mm, f/2.5

- lens: US7808725B2/example-4
- source: US7808725B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.545
- f_number: 2.5
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Medical Systems Corp. from the patent "Taking optical system". It has 6
elements with spherical surfaces only. The focal length is 9.545 mm at f/2.5, with a half field of
9.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.8 | 1.883 / 40.76 |  |
| 2 | infinity | 0.6 | air |  |
| 3 | infinity | 4.1182 | 1.8061 / 40.92 |  |
| 4 | infinity | 5.824 | 1.8061 / 40.92 |  |
| 5 | infinity | 4.2 | 1.8061 / 40.92 |  |
| 6 | infinity | 1.24452 | air |  |
| 7 | 12.438 | 2.3374 | 1.48749 / 70.23 | element 1 |
| 8 | -9.3097 | 1 | 1.84666 / 23.78 | element 2 |
| 9 | -26.4386 | 0.15 | air |  |
| 10 | 8.8271 | 1.7608 | 1.883 / 40.76 | element 3 |
| 11 | 61.0949 | 0.08 | air |  |
| 12 | infinity | 0.03 | air | stop |
| 13 | infinity | 1.6 | 1.514 / 74 |  |
| 14 | infinity | 0.15 | air |  |
| 15 | 7.6343 | 1.0197 | 1.883 / 40.76 | element 4 |
| 16 | 3.4606 | 2.3058 | 1.48749 / 70.23 | element 5 |
| 17 | -448.4619 | 1.50841 | air |  |
| 18 | -6.6428 | 2 | 1.883 / 40.76 | element 6 |
| 19 | infinity | 0.03 | 1.51 / 64.1 |  |
| 20 | infinity | 1 | 1.61062 / 50.5 |  |
| 21 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.545 | mm | 0.0382 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.65 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -0.0830534). The
  patent means something else, or the number was misread.
- The space after surface 6, 17 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
