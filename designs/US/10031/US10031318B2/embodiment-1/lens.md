# Miniature camera lens, 6 elements, 5.06 mm, f/2.28

- lens: US10031318B2/embodiment-1
- source: US10031318B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 2.28
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.06 mm at f/2.28, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02 | 0.663 | 1.545 / 56.1 | element 1, asphere |
| 2 | 22.678 | 0 | air | asphere |
| 3 | infinity | 0.116 | air | stop |
| 4 | 13.094 | 0.254 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.195 | 0.341 | air | asphere |
| 6 | -273.086 | 0.785 | 1.545 / 56.1 | element 3, asphere |
| 7 | -19.931 | 0.23 | air | asphere |
| 8 | 13.808 | 0.543 | 1.583 / 30.2 | element 4, asphere |
| 9 | 6.892 | 0.329 | air | asphere |
| 10 | 3.307 | 0.752 | 1.545 / 56.1 | element 5, asphere |
| 11 | 26.202 | 0.483 | air | asphere |
| 12 | 5.618 | 0.456 | 1.515 / 56.5 | element 6, asphere |
| 13 | 1.599 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.38402 | -9.648E-03 | 2.7216E-03 | -9.4103E-03 | 8.3003E-04 | 2.5702E-03 | -2.3252E-03 | 0 |
| 2 | -54.457 | -4.8961E-02 | 5.5704E-02 | -2.8687E-02 | -2.3022E-02 | 3.0643E-02 | -1.0832E-02 | 0 |
| 4 | -88.11 | -8.8145E-02 | 1.6376E-01 | -1.4101E-01 | 6.8853E-02 | -6.6365E-03 | -4.4649E-03 | 0 |
| 5 | -58.867 | 2.8348E-02 | -7.7801E-03 | 6.3072E-02 | -8.8767E-02 | 6.5007E-02 | -1.5253E-02 | 0 |
| 6 | -90 | -6.2133E-02 | 2.146E-02 | -5.3084E-02 | 6.7226E-02 | -4.9817E-02 | 1.9281E-02 | 0 |
| 7 | -27.917 | -6.6428E-02 | 2.0591E-02 | -1.7208E-02 | -6.5788E-03 | 1.6887E-02 | -8.9705E-03 | 1.7443E-03 |
| 8 | 24.969 | -8.4379E-02 | 6.3894E-02 | -4.36E-02 | 1.0566E-02 | 1.3831E-03 | -9.1877E-04 | 0 |
| 9 | 1.4162 | -1.0525E-01 | 5.5216E-02 | -1.0736E-02 | -7.4316E-03 | 5.8917E-03 | -1.5999E-03 | 1.5782E-04 |
| 10 | -13.646 | 1.5337E-03 | -3.7896E-02 | 2.2466E-02 | -9.9302E-03 | 2.5767E-03 | -3.6527E-04 | 2.4668E-05 |
| 11 | 78.255 | 4.7175E-02 | -3.9651E-02 | 1.4317E-02 | -3.596E-03 | 5.7999E-04 | -5.0047E-05 | 1.7196E-06 |
| 12 | 0.92422 | -1.8348E-01 | 7.8443E-02 | -2.3055E-02 | 4.631E-03 | -5.6546E-04 | 3.7199E-05 | -1.012E-06 |
| 13 | -6.1373 | -8.9385E-02 | 3.4708E-02 | -9.8587E-03 | 1.7775E-03 | -1.8981E-04 | 1.0874E-05 | -2.5772E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.46 | mm | 0.0757 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.41 | mm | 0.315 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.29 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.87 | mm | 0.055 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
