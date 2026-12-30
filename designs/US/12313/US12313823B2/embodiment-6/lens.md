# Wide-angle lens, 5 elements, 0.932 mm, f/2.05

- lens: US12313823B2/embodiment-6
- source: US12313823B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.932
- f_number: 2.05
- half_field_deg: 97.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 6 aspheric surfaces. The focal length is 0.932 mm at f/2.05, with a half field of 97.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.127 behind surface 7, as printed in the patent. The patent counts it from the front of the
  first lens: 7.975 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -7.975 | air | printed place of the stop |
| 2 | 10.97 | 1 | 1.804 / 46.57 | 1 in the patent, element 1 |
| 3 | 2.927 | 2.177 | air | 2 in the patent |
| 4 | -2.884 | 0.894 | 1.5444 / 56.43 | 3 in the patent, element 2, asphere |
| 5 | 2.424 | 1.019 | air | 4 in the patent, asphere |
| 6 | 6.359 | 2.758 | 1.9229 / 20.88 | 5 in the patent, element 3 |
| 7 | -4.784 | 0.07 | air | 6 in the patent |
| 8 | 3.052 | 0.842 | 1.6613 / 76.8 | 7 in the patent, element 4, asphere |
| 9 | 0.746 | 0 | air | 8 in the patent, asphere |
| 10 | 0.746 | 1.659 | 1.5444 / 56.43 | 9 in the patent, element 5, asphere |
| 11 | -1.823 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.4 | 1.5233 / 54.52 | 11 in the patent |
| 13 | infinity | 0.5 | air | 12 in the patent |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.601 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -26.361 | 3.9879E-02 | -1.5349E-02 | 3.6604E-03 | -5.9678E-04 | 6.3199E-05 | -3.7941E-06 | 9.0933E-08 |
| 5 | 0.6871 | 1.7532E-01 | -1.3827E-01 | 1.3839E-01 | -1.1542E-01 | 5.8198E-02 | -1.5011E-02 | 1.4686E-03 |
| 8 | -6.2438 | -1.1484E-02 | 1.9383E-01 | -1.3403E+00 | 4.9301E+00 | -9.874E+00 | 1.0084E+01 | -4.0882E+00 |
| 9 | -0.61996 | -1.8632E-01 | 6.9675E-02 | -6.6477E-01 | 1.5033E+00 | -1.8591E+00 | 1.1943E+00 | -3.3261E-01 |
| 10 | -0.61996 | -1.8632E-01 | 6.9675E-02 | -6.6477E-01 | 1.5033E+00 | -1.8591E+00 | 1.1943E+00 | -3.3261E-01 |
| 11 | -1.6836 | 4.9032E-02 | -1.9371E-01 | 4.9821E-01 | -7.0544E-01 | 5.7102E-01 | -2.4482E-01 | 4.3333E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.932 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.238 | mm | 0.0419 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.276 | mm | 0.0182 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.732 | mm | 0.0139 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.256 | mm | 0.01 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Image height 1.92 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element3` (calculated 3.35695): computed at the patent's 550 nm 'd line',
  not with the listed d-line index.
- **Doubtful value** `f_element4` (calculated -1.74693): about 0.9% off the printed radii and index
  of element 4 (1.6613/76.27, an unusual Abbe number, possibly a misprint); consistent with a
  calculation at the patent's 550 nm with a more dispersive glass.
- Corrected on 2026-12-30: the stop is 0.127 behind surface 7; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 7.975 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 11 micrometers (rms radius); before, the light did
  not get through.
