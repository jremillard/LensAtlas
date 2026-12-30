# Endoscope objective, 6 elements, 1 mm, f/6.97

- lens: US5424877A/embodiment-12
- source: US5424877A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.97
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/6.97.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 10.352 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.0352.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2588 | 1.7682 / 71.79 | element 1 |
| 2 | 2.1401 | 0.4037 | air |  |
| 3 | 2.5543 | 0.207 | 1.78472 / 25.71 | element 2, asphere |
| 4 | 0.5708 | 0.3106 | air |  |
| 5 | infinity | 1.3763 | 1.7725 / 49.66 |  |
| 6 | infinity | 3.6971 | 1.7725 / 49.66 | element 3, stop |
| 7 | -2.5717 | 2.027 | air |  |
| 8 | 4.0195 | 1.4966 | 1.56873 / 63.16 | element 4 |
| 9 | -2.7906 | 1.1387 | 1.84666 / 23.78 | element 5 |
| 10 | infinity | 0.7593 | 1.56384 / 60.69 | element 6 |
| 11 | -5.6376 | 4.0229 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.9607E-01 | -1.2207E-02 | 0 |
| 11 | -1.8118 | 8.5868E-03 | -2.8924E-04 | -6.2463E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of element 6 is printed as "1.5638A". It is the glass with 1.56384 of the other
  embodiments.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected:** the calculated image distance was 3.934462 here. The narrow beam on the axis meets at 4.0229;
  two separate calculations agree on this.
