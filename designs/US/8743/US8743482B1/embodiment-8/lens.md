# Miniature camera lens, 6 elements, 3.97 mm, f/2.2

- lens: US8743482B1/embodiment-8
- source: US8743482B1
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.2
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.97 mm at f/2.2, with a
half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.187 | air | stop |
| 2 | 1.746 | 0.769 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.818 | 0.126 | air | asphere |
| 4 | -3.373 | 0.233 | 1.64 / 23.3 | element 2, asphere |
| 5 | 13.453 | 0.228 | air | asphere |
| 6 | 3.218 | 0.38 | 1.53 / 55.8 | element 3, asphere |
| 7 | 12.152 | 0.229 | air | asphere |
| 8 | -2.792 | 0.555 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.068 | 0.205 | air | asphere |
| 10 | -1.347 | 0.321 | 1.53 / 55.8 | element 5, asphere |
| 11 | -1.689 | 0.03 | air | asphere |
| 12 | 2.169 | 0.953 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.279 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.091263 | -1.1722E-02 | 2.1259E-02 | -5.6511E-02 | -9.1757E-03 | 7.142E-02 | -6.2451E-02 | 0 |
| 3 | -30 | -4.2551E-02 | 4.6027E-04 | -7.3575E-02 | -1.0768E-02 | 4.6819E-02 | -1.8693E-02 | 0 |
| 4 | -28.746 | -3.0626E-02 | 1.1853E-01 | -1.0032E-01 | -1.2878E-01 | 2.0527E-01 | -6.3014E-02 | 0 |
| 5 | -30 | 1.6387E-02 | 9.9822E-02 | 1.7614E-02 | -2.0723E-01 | 2.3407E-01 | -7.8244E-02 | 0 |
| 6 | -1.7079 | -1.55E-01 | 1.2161E-02 | 2.2829E-02 | -8.9234E-02 | 3.9046E-02 | 3.2983E-03 | 0 |
| 7 | -30 | -5.5605E-02 | -3.6769E-02 | -1.1646E-02 | -1.9074E-02 | 6.8854E-03 | 2.647E-03 | 0 |
| 8 | -8.1482 | -9.9455E-02 | 6.4068E-03 | 1.9142E-02 | -5.3749E-02 | -2.3459E-02 | 8.9452E-02 | -3.8015E-02 |
| 9 | 0.6862 | -1.7032E-01 | 7.2072E-02 | -9.1827E-03 | 2.0914E-02 | -3.9963E-03 | -2.1773E-03 | 5.0481E-04 |
| 10 | -9.0254 | -1.8476E-01 | -1.0849E-01 | 2.0092E-01 | -5.7594E-02 | -1.3515E-02 | 4.3002E-03 | 2.777E-04 |
| 11 | -0.48985 | 3.2122E-02 | -5.7075E-02 | 2.2003E-02 | 1.0871E-02 | -2.4973E-03 | -2.5143E-03 | 6.7855E-04 |
| 12 | -29.874 | -1.6998E-01 | 7.2459E-02 | -4.2079E-02 | 2.0922E-02 | -5.8598E-03 | 8.5458E-04 | -5.096E-05 |
| 13 | -5.9733 | -6.1886E-02 | 2.5216E-02 | -9.2237E-03 | 2.3335E-03 | -3.8373E-04 | 3.5257E-05 | -1.3318E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
