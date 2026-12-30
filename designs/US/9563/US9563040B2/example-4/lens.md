# Endoscope objective, 8 elements, 0.702 mm

- lens: US9563040B2/example-4
- source: US9563040B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.702
- f_number: 4.7
- half_field_deg: 75.0
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Wide-angle optical system and
endoscope". It has 8 elements and 3 aspheric surfaces. The focal length is 0.702 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.379325 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.335196 | 1.883 / 40.8 | element 1 |
| 2 | 1.00847 | 0.469274 | air |  |
| 3 | 1.73184 | 0.470085 | 1.9591 / 17.4 | element 2 |
| 4 | 2.91464 | 0.351955 | air |  |
| 5 | -11.88457 | 1.005587 | 1.5163 / 64.1 | element 3, asphere |
| 6 | 1.82961 | 0.52514 | air | asphere |
| 7 | -1.64469 | 0.883901 | 1.816 / 46.6 | element 4 |
| 8 | -1.81306 | 0.111732 | air |  |
| 9 | infinity | 0.209578 | air | stop |
| 10 | 14.52514 | 0.782119 | 1.816 / 46.6 | element 5 |
| 11 | -5.0098 | 0.111732 | air |  |
| 12 | 4.00733 | 1.428177 | 1.816 / 46.6 | element 6 |
| 13 | -2.27022 | 0.391061 | 1.9591 / 17.4 | element 7 |
| 14 | -12.63447 | 0.111732 | air |  |
| 15 | infinity | 0.670391 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.111732 | air |  |
| 17 | 8.45282 | 1.184413 | 1.8061 / 40.9 | element 8 |
| 18 | -21.83998 | 0.52514 | air | asphere |
| 19 | infinity | 0.636872 | 1.5163 / 64.1 |  |
| 20 | infinity | 0.558659 | 1.5163 / 64.1 |  |
| 21 | infinity | -0.0187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 7.16898E-02 | -6.89122E-02 | 5.74472E-03 | 2.04598E-02 |
| 6 | -0.130259 | 5.31045E-02 | -6.89122E-02 | 2.12911E-02 | -2.79626E-03 |
| 18 | 0 | -4.09946E-03 | 6.10747E-02 | -3.68003E-02 | 7.9625E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.702 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Corrected:** the calculated image distance was -0.071069 here. The narrow beam on the axis meets at -0.0187;
  two separate calculations agree on this.
