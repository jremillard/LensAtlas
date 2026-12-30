# Zoom lens, embodiment 3

- lens: US5818646A/embodiment-3
- source: US5818646A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 3.1
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 4 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 3.1, with a half field
of 30.85 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.46 | 0.72 | 0.17 | 0.8227982 |
| 2 | 3.11 | not given | not given | 1.59 | 1.04 | 0.34 | 0.55 | 0.8148984 |
| 3 | 10 | 3.1 | 3.4 | 2.53 | 0.1 | 0.72 | 0.17 | 0.8361933 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.869 | 0.17 | 1.846659 / 23.8 | element 1 |
| 2 | 4.043 | 0.04 | air |  |
| 3 | 4.223 | 0.91 | 1.696797 / 55.5 | element 2 |
| 4 | -13.739 | 0.04 | air |  |
| 5 | 3.05 | 0.54 | 1.804 / 46.6 | element 3 |
| 6 | 8.666 | d6 | air |  |
| 7 | 7.481 | 0.12 | 1.882997 / 40.8 | element 4 |
| 8 | 0.965 | 0.48 | air |  |
| 9 | -1.187 | 0.12 | 1.603112 / 60.7 | element 5 |
| 10 | 1.528 | 0.42 | 1.846659 / 23.8 | element 6 |
| 11 | -34.635 | d11 | air |  |
| 12 | 1.43 | 0.54 | 1.583126 / 59.4 | element 7, asphere |
| 13 | 14.198 | 0.17 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1.662 | 0.12 | 1.922862 / 20.9 | element 8 |
| 16 | 0.954 | 0 | air |  |
| 17 | 0.95 | 0.76 | 1.6691 / 55.4 | element 9, asphere |
| 18 | -3.568 | d18 | air | asphere |
| 19 | -10.33 | 0.12 | 1.6691 / 55.4 | element 10 |
| 20 | 2.322 | 0.18 | air | asphere |
| 21 | infinity | 0.85 | 1.51633 / 64.2 | glass block |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.36277 | 1.70026E-02 | 5.08443E-04 | 0 |
| 17 | -0.00202067 | -3.69901E-02 | 1.18705E-02 | 0 |
| 18 | -18.4083 | 1.52775E-02 | 2.53454E-02 | 0 |
| 20 | -41.1618 | 3.02257E-01 | -3.40681E-01 | 1.61989E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 3.11 | mm | 0.0124 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table was read by an AI from the text of the patent and traced before it was taken.
